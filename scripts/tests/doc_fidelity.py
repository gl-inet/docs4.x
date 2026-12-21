"""Narrow source-relative assertions for documentation tests, not a translator.

Only explicitly literal fields are compared. Section/order/link/image URL/code
block/IP/version validation belongs to i18n_check and anchors. Localized-only
sections (including approved legal text) are not inspected.
"""
from collections import Counter
from dataclasses import dataclass
from html.parser import HTMLParser
from pathlib import Path
import re
import subprocess
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import translation_delta


HEADING = re.compile(r"(?m)^#{1,6} .*?\{#([^}]+)\}[^\n]*$")


def fidelity_source(root, source, lang, current, target, cache):
    """Check an unchanged pending translation against its recorded English.

    New/unrecorded translations and edited targets still use current English.
    A pending baseline must be available and match its recorded content hash;
    missing history or corrupt metadata must not silently disable assertions.
    This reads the cache only; scheduled translation remains responsible for sync.
    """
    record = translation_delta.target_record(cache, source, lang)
    path = Path(source)
    source_hash = record.get('source_hash')
    if not source_hash or source_hash in translation_delta.sync_hashes(path, current):
        return current
    target_hash = translation_delta.sha256_text(target)
    if target_hash != record.get('target_hash'):
        return current
    blob = record.get('source_blob')
    if not isinstance(blob, str) or not re.fullmatch(r'[0-9a-f]{40}|[0-9a-f]{64}', blob):
        raise ValueError(f'{source} ({lang}): pending translation has no valid source_blob')
    result = subprocess.run(['git', 'cat-file', 'blob', blob], cwd=root,
                            capture_output=True)
    if result.returncode:
        raise ValueError(f'{source} ({lang}): recorded English blob unavailable; fetch full history')
    baseline = translation_delta.normalized_text(result.stdout)
    if source_hash not in translation_delta.sync_hashes(path, baseline):
        raise ValueError(f'{source} ({lang}): recorded English blob does not match source_hash')
    return baseline


def sections(text):
    """Return direct section bodies keyed by English-owned IDs, not titles."""
    matches = list(HEADING.finditer(text))
    return {match[1]: text[match.end():matches[i + 1].start() if i + 1 < len(matches) else len(text)]
            for i, match in enumerate(matches)}


def unfenced(text):
    lines, fence = [], None
    for line in text.splitlines(keepends=True):
        marker = re.match(r"^\s*(`{3,}|~{3,})", line)
        if fence:
            if marker and marker[1][0] == fence[0] and len(marker[1]) >= len(fence):
                fence = None
        elif marker:
            fence = marker[1]
        else:
            lines.append(line)
    return ''.join(lines)


def body(text):
    # Drop descriptive image alts and destinations, but retain visible article
    # link text: it may contain a literal model or UI label.
    text = re.sub(r"!\[[^\]]*\]\([^\n)]*\)", "", unfenced(text))
    return re.sub(r"\[([^\]]*)\]\([^\n)]*\)", r"\1", text)


class Media(HTMLParser):
    def __init__(self):
        super().__init__()
        self.values = []

    def handle_starttag(self, tag, attrs):
        if tag in ("iframe", "img"):
            self.values.append((tag, sorted((k, v) for k, v in attrs
                                           if k not in ("alt", "title", "aria-label"))))


def resources(text):
    parser = Media()
    parser.feed(unfenced(text))
    # MkDocs image attribute lists: whitespace and quote style are immaterial.
    attrs = []
    for match in re.finditer(r"!\[[^\]]*\]\([^\n]*?\)(?:\{([^}\n]*)\})?", unfenced(text)):
        attrs.append(sorted((m[1], next(v for v in m.groups()[1:] if v is not None))
                            for m in re.finditer(r'''([\w-]+)=(?:"([^"]*)"|'([^']*)'|([^\s]+))''', match[1] or "")))
    return parser.values, attrs


def model_rows(text):
    # Whole rows are literal product identifiers/names + technical role markers,
    # only for model-only bullets. Free explanatory prose is not a model list.
    return [re.sub(r"\s+", " ", line.strip())
            for line in body(text).splitlines()
            if re.fullmatch(r"\s*-\s*[*※]?\s*GL-[A-Z0-9][A-Za-z0-9/ -]*\s*\([^()]+\)(?:\s*\([^()]+\))?\s*", line)]


@dataclass(frozen=True)
class Table:
    section: str
    # Column -> regex for its literal data. None means the entire cell is data.
    columns: tuple


def table_rows(text):
    rows = [tuple(c.strip() for c in line.strip().split("|")[1:-1])
            for line in text.splitlines() if line.lstrip().startswith("|")]
    return [row for row in rows if row and not all(re.fullmatch(r"[: -]+", c) for c in row)][1:]


def compare(source, target, *, literals=(), tables=(), fields=()):
    """Return actionable mismatches; literals are approved UI/command fields.

    Literal occurrences are compared per shared section, not globally, so moving
    a port/command to a different procedure cannot satisfy a missing field.
    Counts are always derived from current English, never frozen in a profile.
    """
    errors = []
    en, ko = sections(source), sections(target)
    en_titles = {m[1]: m[0].split('{#', 1)[0] for m in HEADING.finditer(source)}
    ko_titles = {m[1]: m[0].split('{#', 1)[0] for m in HEADING.finditer(target)}
    for pattern in fields:
        if not re.search(pattern, body(source)):
            errors.append(f"profile maintenance: source field absent: {pattern!r}")
    for literal in literals:
        if literal not in body(source):
            errors.append(f"profile maintenance: source literal absent: {literal!r}")
    for table in tables:
        for language, parts in (("source", en), ("target", ko)):
            if table.section not in parts:
                errors.append(f"{table.section}: table profile section absent in {language}")
                continue
            rows = table_rows(parts[table.section])
            if not rows or any(col < 0 or any(col >= len(row) for row in rows)
                               for col, _ in table.columns):
                errors.append(f"{table.section}: invalid {language} table profile columns/data")
    for section in en.keys() & ko.keys():
        a, b = en[section], ko[section]

        def equal(field, expected, actual):
            if expected != actual:
                errors.append(f"{section}: {field}: {expected!r} != {actual!r}")

        equal("inline code", Counter(re.findall(r"(?<!`)`([^`\n]+)`(?!`)", unfenced(a))),
              Counter(re.findall(r"(?<!`)`([^`\n]+)`(?!`)", unfenced(b))))
        # Prose may repeat a model instead of an English pronoun or reorder
        # a comparison. Lists below retain multiplicity, order and role marks.
        equal("heading models", re.findall(r"GL-[A-Z]+[0-9][A-Za-z0-9-]*", body(en_titles[section])),
              re.findall(r"GL-[A-Z]+[0-9][A-Za-z0-9-]*", body(ko_titles[section])))
        equal("models", set(re.findall(r"GL-[A-Z]+[0-9][A-Za-z0-9-]*", body(a))),
              set(re.findall(r"GL-[A-Z]+[0-9][A-Za-z0-9-]*", body(b))))
        equal("model roles", model_rows(a), model_rows(b))
        equal("media attributes", resources(a), resources(b))
        # Explicit arrow-separated bold spans denote literal navigation, unlike
        # arbitrary bold prose. Compare paths, not all emphasized words.
        path_pattern = r"\*\*[^*\n]+\*\*(?:\s*->\s*\*\*[^*\n]+\*\*)+"
        def paths(text):
            return Counter(re.sub(r"\s*->\s*", " -> ", value)
                           for value in re.findall(path_pattern, body(text)))
        equal("UI paths", paths(a), paths(b))
        for pattern in fields:
            equal(f"field {pattern}", Counter(re.findall(pattern, body(a))),
                  Counter(re.findall(pattern, body(b))))
        for literal in literals:
            equal(f"literal {literal}", body(a).count(literal), body(b).count(literal))
        for table in tables:
            if table.section != section:
                continue
            def values(text):
                return [tuple(cell if pattern is None else re.findall(pattern, cell)
                              for col, pattern in table.columns
                              for cell in [row[col] if col < len(row) else "<missing cell>"])
                        for row in table_rows(text)]
            equal("table data", values(a), values(b))
    return errors
