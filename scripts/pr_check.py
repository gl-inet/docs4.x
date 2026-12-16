#!/usr/bin/env python3
"""Content checks for the lines a pull request adds to the documentation.

Usage:
  python scripts/pr_check.py --base origin/master [--languagetool URL]

Only added or changed lines are checked, so old problems in a page do not
block an unrelated change. Errors fail the check; warnings are only reported.

  spelling   (error)    typos in English pages, found by codespell; words that
                        are not typos go into scripts/codespell_ignore.txt
  images     (error)    image URLs that return 404, in every language
  grammar    (warning)  grammar problems in English pages, found by a
                        LanguageTool server; skipped without --languagetool
  heading-id (warning)  English heading IDs that a page no longer has; update
                        localized IDs and in-repository links and redirects
  alt-text   (warning)  file-name-like alt text whose number differs from the
                        image file name, e.g. ![vpnsafe4](.../vpnsafe3.jpg)
  copied-link (warning) an "Official Website" link of an English page that is
                        also used under another heading of the page
  relative-link (error) a source-relative article link converted to an absolute
                        documentation-site URL in a translation

Structure checks (heading IDs, anchors, localized pages) are run by
``python scripts/precommit.py --base origin/master``.

Inside GitHub Actions, findings are written as annotations on the pull request
and as a table in the job summary.
"""

from __future__ import annotations

import argparse
import json
import os
import re
import subprocess
import sys
import urllib.error
import urllib.parse
import urllib.request
from bisect import bisect_right
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from dataclasses import dataclass
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import anchors  # noqa: E402
import i18n_check  # noqa: E402

REPO_ROOT = anchors.REPO_ROOT
PAGE_RE = re.compile(r"^docs/(?P<lang>[a-z]{2})/docs/.+\.md$")
HUNK_RE = re.compile(r"^@@ -\S+ \+(\d+)(?:,(\d+))? @@")
CODESPELL_RE = re.compile(r"^(?P<line>\d+): (?P<word>.+?) ==> (?P<fix>.+)$")
CODESPELL_IGNORE = Path(__file__).resolve().parent / "codespell_ignore.txt"
IMAGE_ALT_RE = re.compile(r"!\[([^\]\s]*\d[^\]\s]*)\]\(\s*<?([^)\s>]+)")
OFFICIAL_LINK_RE = re.compile(r"\[Official Website\]\((https?://[^)\s]+)\)", re.I)

# Turns a Markdown line into plain prose for LanguageTool; replacements keep
# the sentence readable.
GRAMMAR_SUBS = (
    (re.compile(r"\{[#.:][^}\n]*\}|\{\s*\w+=[^}\n]*\}"), ""),  # attribute blocks
    (re.compile(r"!\[[^\]]*\]\([^)]*\)"), ""),  # images
    (re.compile(r"\[([^\]]*)\]\([^)]*\)"), r"\1"),  # links keep their text
    (re.compile(r"`[^`\n]+`"), "X"),  # inline code
    (re.compile(r"<[^>]+>"), " "),  # HTML tags
    (re.compile(r"https?://\S+"), "example.com"),
    (re.compile(r"\*\*|__|(?<![\w*])\*(?=\S)|(?<=\S)\*(?![\w*])"), ""),  # emphasis markers
    (re.compile(r"^[ \t]*(?:#{1,6}[ \t]+|(?:!!!|\?\?\?\+?|===\+?)[ \t]*\w*[ \t]*|[-*+][ \t]+|\d+\.[ \t]+)"), ""),
    (re.compile(r"^[ \t]*>[ \t]?"), ""),  # block quotes
)
# Rules that do not fit Markdown fragments, or that codespell covers.
GRAMMAR_DISABLED_RULES = (
    "MORFOLOGIK_RULE_EN_US",
    "UPPERCASE_SENTENCE_START",
    "PUNCTUATION_PARAGRAPH_END",
    "WHITESPACE_RULE",
    "COMMA_PARENTHESIS_WHITESPACE",
    "EN_UNPAIRED_BRACKETS",
    "EN_UNPAIRED_QUOTES",
    "DASH_RULE",
    "ARROWS",
    "COMMA_COMPOUND_SENTENCE",
)
GRAMMAR_DISABLED_CATEGORIES = ("TYPOGRAPHY", "CASING", "STYLE", "REDUNDANCY", "PLAIN_ENGLISH")
GRAMMAR_CHUNK = 15000  # characters per request; the public API accepts 20 KB


@dataclass
class Finding:
    level: str  # "error" or "warning"
    check: str
    path: str
    line: int
    message: str


def git(*args: str) -> str:
    return subprocess.run(
        ["git", *args], check=True, capture_output=True, text=True, encoding="utf-8", cwd=REPO_ROOT,
    ).stdout


def changed_paths(base: str, prefix: str = "docs/") -> list[tuple[str, str]]:
    """NUL records preserve Unicode, tabs, spaces and quoted filenames."""
    fields = git("diff", f"{base}...HEAD", "--name-status", "-z", "--find-renames",
                 "--diff-filter=AMR", "--", prefix).split("\0")
    result = []
    index = 0
    while index < len(fields) and fields[index]:
        status, old = fields[index:index + 2]
        index += 2
        new = old
        if status.startswith("R"):
            new = fields[index]
            index += 1
        result.append((old, new))
    return result


def added_lines(base: str) -> dict[str, set[int]]:
    result = {}
    merge_base = git("merge-base", base, "HEAD").strip()
    for old, path in changed_paths(base):
        if not PAGE_RE.match(path):
            continue
        # A rename may coexist with a new file at its old path. Compare the
        # two blobs directly so the recreated file's hunks cannot leak in.
        revisions = ([f"{merge_base}:{old}", f"HEAD:{path}"] if old != path
                     else [f"{base}...HEAD", "--", path])
        diff = git("diff", "--unified=0", "--no-color", "--no-ext-diff",
                   "--no-textconv", *revisions)
        numbers = set()
        for line in diff.splitlines():
            if hunk := HUNK_RE.match(line):
                start, count = int(hunk[1]), int(hunk[2] or 1)
                numbers.update(range(start, start + count))
        if numbers:
            result[path] = numbers
    return result


def page_lines(path: str) -> list[str]:
    return git("show", f"HEAD:{path}").splitlines()


def prose_lines(lines: list[str]):
    """Yield (line number, line) for lines outside front matter, code fences and table rules."""
    fence: str | None = None
    for index in range(anchors.front_matter_end(lines), len(lines)):
        raw = lines[index]
        fence_match = anchors.FENCE_RE.match(raw)
        if fence is not None:
            if (fence_match and fence_match.group(1)[0] == fence[0]
                    and len(fence_match.group(1)) >= len(fence)
                    and not raw[fence_match.end():].strip()):
                fence = None
            continue
        if fence_match:
            fence = fence_match.group(1)
            continue
        if not raw.strip() or i18n_check.TABLE_RULE_RE.match(raw):
            continue
        yield index + 1, raw


def spelling_text(raw: str) -> str:
    """Mask literal code and Markdown/HTML attributes, retaining prose and lines."""
    text = re.sub(r"(`+)(?!`)(.*?)\1(?!`)", " ", raw)
    text = re.sub(r"\{[#.:][^}\n]*\}|\{\s*\w+=[^}\n]*\}", " ", text)
    return re.sub(r"<[^>]+>", " ", text)


def check_spelling(pages: dict[str, set[int]]) -> list[Finding]:
    findings = []
    for path, numbers in pages.items():
        if not path.startswith("docs/en/"):
            continue
        # Preserve original line numbers, but do not spellcheck code or metadata.
        lines = page_lines(path)
        allowed = dict(prose_lines(lines))
        text = "\n".join(spelling_text(raw) if number in numbers and number in allowed else ""
                         for number, raw in enumerate(lines, 1))
        command = [sys.executable, "-m", "codespell_lib", "--stdin-single-line", "--disable-colors",
                   "--uri-ignore-words-list", "*",
                   "--ignore-words", str(CODESPELL_IGNORE), "-"]
        try:
            output = subprocess.run(command, input=text, capture_output=True, text=True,
                                    encoding="utf-8", cwd=REPO_ROOT)
        except OSError as error:
            findings.append(Finding("error", "spelling", path, 1, f"codespell did not run: {error}"))
            continue
        if output.returncode not in (0, 65):
            print(output.stderr, file=sys.stderr)
            findings.append(Finding("error", "spelling", path, 1, "codespell did not run; see the log"))
            continue
        for line in output.stdout.splitlines():
            if match := CODESPELL_RE.match(line):
                number = int(match["line"])
                if number in numbers and number in allowed:
                    findings.append(Finding("error", "spelling", path, number,
                        f'"{match["word"]}" may be a typo; did you mean: {match["fix"]}? '
                        'If correct, add it to scripts/codespell_ignore.txt.'))
    return findings


def url_status(url: str) -> int | str:
    """Return the HTTP status of ``url``, or an error message."""
    headers = {"User-Agent": "docs4.x-pr-check"}
    for method in ("HEAD", "GET"):
        request = urllib.request.Request(url, method=method, headers=headers)
        try:
            with urllib.request.urlopen(request, timeout=20) as response:
                return response.status
        except urllib.error.HTTPError as error:
            if method == "HEAD" and error.code in (403, 404, 405, 410):
                continue  # confirm HEAD failures with GET before reporting a missing image
            return error.code
        except (urllib.error.URLError, TimeoutError, OSError) as error:
            return str(getattr(error, "reason", error))
    return "no response"


def check_images(pages: dict[str, set[int]]) -> list[Finding]:
    uses: list[tuple[str, int, str]] = []
    for path, numbers in pages.items():
        for number, raw in prose_lines(page_lines(path)):
            if number not in numbers:
                continue
            for regex in i18n_check.IMAGE_RES:
                uses.extend((path, number, url) for url in regex.findall(raw) if url.startswith(("http://", "https://")))
    urls = sorted({url for _, _, url in uses})
    with ThreadPoolExecutor(max_workers=16) as pool:
        statuses = dict(zip(urls, pool.map(url_status, urls)))
    findings = []
    for path, number, url in uses:
        status = statuses[url]
        if status == 404 or status == 410:
            findings.append(Finding("error", "images", path, number, f"image not found (HTTP {status}): {url}"))
        elif status != 200:
            findings.append(Finding("warning", "images", path, number, f"image could not be checked ({status}): {url}"))
    return findings


def grammar_text(raw: str) -> str:
    text = raw
    for regex, replacement in GRAMMAR_SUBS:
        text = regex.sub(replacement, text)
    # A table row is a set of separate cells.
    if raw.lstrip().startswith("|"):
        text = "\n\n".join(cell.strip() for cell in text.strip().strip("|").split("|"))
    return re.sub(r"[ \t]+", " ", text).strip()


def languagetool(url: str, text: str) -> list[dict]:
    data = urllib.parse.urlencode({
        "text": text,
        "language": "en-US",
        "disabledRules": ",".join(GRAMMAR_DISABLED_RULES),
        "disabledCategories": ",".join(GRAMMAR_DISABLED_CATEGORIES),
    }).encode()
    request = urllib.request.Request(f"{url.rstrip('/')}/v2/check", data=data,
                                     headers={"User-Agent": "docs4.x-pr-check"})
    with urllib.request.urlopen(request, timeout=120) as response:
        return json.load(response)["matches"]


def check_grammar(pages: dict[str, set[int]], url: str) -> list[Finding]:
    findings = []
    for path, numbers in pages.items():
        if not path.startswith("docs/en/"):
            continue
        # Each line is sent as its own paragraph; chunks hold whole lines.
        chunks: list[tuple[str, list[int], list[int]]] = []
        text, starts, line_numbers = "", [], []
        for number, raw in prose_lines(page_lines(path)):
            if number not in numbers or not (prose := grammar_text(raw)):
                continue
            if text and len(text) + len(prose) > GRAMMAR_CHUNK:
                chunks.append((text, starts, line_numbers))
                text, starts, line_numbers = "", [], []
            starts.append(len(text))
            line_numbers.append(number)
            text += prose + "\n\n"
        if text:
            chunks.append((text, starts, line_numbers))
        for text, starts, line_numbers in chunks:
            try:
                matches = languagetool(url, text)
            except (urllib.error.URLError, TimeoutError, OSError, ValueError) as error:
                findings.append(Finding("warning", "grammar", path, line_numbers[0],
                                        f"grammar check failed: {getattr(error, 'reason', error)}"))
                continue
            for match in matches:
                position = bisect_right(starts, match["offset"]) - 1
                context = match["context"]
                excerpt = context["text"][context["offset"]:context["offset"] + context["length"]]
                suggestions = ", ".join(r["value"] for r in match.get("replacements", [])[:3])
                message = f'{match["message"]} "{excerpt}"'
                if suggestions:
                    message += f" -> {suggestions}"
                findings.append(Finding("warning", "grammar", path, line_numbers[position],
                                        f'{message} [{match["rule"]["id"]}]'))
    return findings


def check_alt_text(pages: dict[str, set[int]]) -> list[Finding]:
    """Flag alt texts like vpnsafe4 on vpnsafe3.jpg: same name, different number."""
    def letters(name: str) -> str:
        return re.sub(r"[\d_.-]", "", name.lower())

    findings = []
    for path, numbers in pages.items():
        for number, raw in prose_lines(page_lines(path)):
            if number not in numbers:
                continue
            for alt, url in IMAGE_ALT_RE.findall(raw):
                stem = url.rsplit("/", 1)[-1].rsplit(".", 1)[0]
                same_name = re.sub(r"[_.-]", "", alt.lower()) == re.sub(r"[_.-]", "", stem.lower())
                if not same_name and letters(alt) == letters(stem):
                    findings.append(Finding("warning", "alt-text", path, number,
                                            f'alt text "{alt}" does not match the image file "{stem}"'))
    return findings


def check_copied_links(pages: dict[str, set[int]]) -> list[Finding]:
    """Flag an "Official Website" link that is also used under another heading, e.g. copied from another provider."""
    findings = []
    for path, numbers in pages.items():
        if not path.startswith("docs/en/"):
            continue
        lines = page_lines(path)
        starts = [h.index + 1 for h in anchors.parse_headings([f"{text}\n" for text in lines])]
        uses: dict[str, list[tuple[int, int]]] = {}  # url -> (section start, line)
        for number, raw in prose_lines(lines):
            for url in OFFICIAL_LINK_RE.findall(raw):
                section = starts[bisect_right(starts, number) - 1] if starts and starts[0] <= number else 0
                uses.setdefault(url, []).append((section, number))
        for url, places in uses.items():
            if len({section for section, _ in places}) < 2:
                continue
            for section, number in places:
                if number in numbers:
                    others = ", ".join(str(n) for s, n in places if s != section)
                    findings.append(Finding("warning", "copied-link", path, number,
                                            f"this Official Website link is also used on line(s) {others} "
                                            f"under another heading; check it belongs to this section: {url}"))
    return findings


def check_relative_links(pages: dict[str, set[int]]) -> list[Finding]:
    """Keep source-relative links relative, independently of URL equivalence checks."""
    findings = []
    for path, numbers in pages.items():
        match = PAGE_RE.match(path)
        if not match or match['lang'] == 'en':
            continue
        rel = path.split('/docs/', 1)[1]
        source = f'docs/en/docs/{rel}'
        try:
            source_lines = page_lines(source)
        except subprocess.CalledProcessError:
            continue
        relative_targets = set()
        absolute_budget = Counter()
        for _, raw in prose_lines(source_lines):
            for pattern in i18n_check.LINK_RES:
                for link in pattern.findall(raw):
                    parsed = urllib.parse.urlsplit(link)
                    if not parsed.scheme and not parsed.netloc and not link.startswith('/'):
                        relative_targets.add(i18n_check.normalize_link(rel, link))
                    elif parsed.scheme in ('http', 'https') and parsed.netloc == 'docs.gl-inet.com':
                        absolute_budget[i18n_check.normalize_link(rel, link)] += 1
        for number, raw in prose_lines(page_lines(path)):
            for pattern in i18n_check.LINK_RES:
                for link in pattern.findall(raw):
                    parsed = urllib.parse.urlsplit(link)
                    target = i18n_check.normalize_link(rel, link)
                    if parsed.scheme in ('http', 'https') and parsed.netloc == 'docs.gl-inet.com':
                        # Preserve intentional source-absolute occurrences, including when
                        # the same article also has relative links elsewhere in the page.
                        if absolute_budget[target]:
                            absolute_budget[target] -= 1
                            continue
                        if number not in numbers or target not in relative_targets:
                            continue
                        findings.append(Finding(
                            'error', 'relative-link', path, number,
                            f'English uses a relative article link for {link}; preserve its relative '
                            'path and fragment instead of linking to a published language site. '
                            'Translate missing destinations rather than hiding them with absolute URLs.',
                        ))
    return findings


def explicit_ids(lines: list[str]) -> set[str]:
    return {h.explicit_id for h in anchors.parse_headings(lines) if h.explicit_id}


def check_heading_ids(base: str) -> list[Finding]:
    merge_base = git("merge-base", base, "HEAD").strip()
    findings = []
    for old, new in changed_paths(base, "docs/en/docs/"):
        if not PAGE_RE.match(new):
            continue
        # Added pages have no prior IDs.
        try:
            before = explicit_ids(git("show", f"{merge_base}:{old}").splitlines(keepends=True))
        except subprocess.CalledProcessError:
            continue
        after = explicit_ids([f"{text}\n" for text in page_lines(new)])
        removed = sorted(before - after)
        if removed:
            findings.append(Finding(
                "warning", "heading-id", new, 1,
                f"heading IDs removed: {', '.join(removed)}. IDs follow the current English title; "
                "update matching localized IDs and in-repository anchor links and redirects. "
                "No separate migration approval or external-bookmark alias is required.",
            ))
    return findings


def escape(value: str, property_value: bool = False) -> str:
    value = value.replace("%", "%25").replace("\r", "%0D").replace("\n", "%0A")
    return value.replace(":", "%3A").replace(",", "%2C") if property_value else value


def report(findings: list[Finding]) -> None:
    in_actions = os.environ.get("GITHUB_ACTIONS") == "true"
    for f in findings:
        if in_actions:
            print(f"::{f.level} file={escape(f.path, True)},line={f.line},title={escape(f.check, True)}::{escape(f.message)}")
        else:
            print(f"{f.level.upper()} [{f.check}] {f.path}:{f.line}: {f.message}")
    summary = os.environ.get("GITHUB_STEP_SUMMARY")
    if summary:
        with open(summary, "a", encoding="utf-8") as out:
            out.write("## Documentation content checks\n\n")
            if not findings:
                out.write("No problems found on the changed lines.\n")
                return
            out.write("| Level | Check | Location | Message |\n|---|---|---|---|\n")
            for f in findings:
                message = f.message.replace("|", "\\|")
                out.write(f"| {f.level} | {f.check} | `{f.path}:{f.line}` | {message} |\n")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Check the lines a pull request adds to the docs.")
    parser.add_argument("--base", required=True, help="compare with this ref, e.g. origin/master")
    parser.add_argument("--languagetool", metavar="URL", help="LanguageTool server for the grammar check")
    args = parser.parse_args(argv)
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")

    pages = added_lines(args.base)
    findings = check_spelling(pages) + check_images(pages)
    if args.languagetool:
        findings += check_grammar(pages, args.languagetool)
    else:
        print("grammar: skipped, no --languagetool server given")
    findings += (check_heading_ids(args.base) + check_alt_text(pages)
                 + check_copied_links(pages) + check_relative_links(pages))
    findings.sort(key=lambda f: (f.path, f.line, f.check))

    report(findings)
    errors = sum(f.level == "error" for f in findings)
    warnings = len(findings) - errors
    print(f"{len(pages)} changed page(s): {errors} error(s), {warnings} warning(s).")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
