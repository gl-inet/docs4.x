You are running the repository's scheduled translation sync in a clean checkout of the `master` revision recorded by this workflow's prepare job.

Use the `$glinet-docs-translation` skill and follow its Incremental Sync Workflow exactly. Read the repository `AGENTS.md`, the complete `.translation-cache.json` delta report at `.codex-run/translation-delta.json`, `.agents/skills/glinet-docs-translation/references/common.md`, and the target-language references before editing localized files.

Korean (`ko`, `한국어`) is now an active public translation target. This launch decision supersedes preparation-only or inactive-Korean guidance in the translation skill and Korean reference: include Korean in routine syncs, default checks, cache marking, and strict builds. Keep its Downloads page entirely excluded, keep Manuals entry points directed to `/router/en/4/downloads/`, and do not infer Korean PDF URLs or firmware UI support. All other translation, scope, security, and review rules remain unchanged.

## Preconditions

- Confirm the current branch is `master` and the working tree is clean. The workflow already checked out the prepared source SHA and restored the `master` branch at that revision; do not fetch, pull, switch to another revision, or create a different branch.
- If the branch or working tree precondition fails, stop without editing and return `status: blocked`.
- Treat the cache delta report as the source set. Each `hash_mismatch` and `cache_missing` entry lists the languages that are out of date for that English file; sync exactly those languages (plus necessary localized anchor-link/redirect repairs for title changes below) and do not infer the set only from recent commits.
- For each out-of-date file and language, run `python scripts/translation_delta.py diff <en-file> --lang <lang>` to see what English changed since that language was synced. If it reports no stored English version, compare the whole English and localized pages.
- Skip trailing `## Regulatory Statements` sections as required by the skill. For `de`, `es`, `fr`, `pl`, `it`, and `ja`, compare the Downloads introduction with English on every sync and update only the heading, opening explanatory paragraphs, and disclaimer when they differ, preserving the model download list byte-for-byte. Skip the Downloads page entirely for `nl`, `sv`, `uk`, and `ko`.

## Heading IDs and initial diagnostics {#heading-ids-and-initial-diagnostics}

- Heading IDs follow the current English title in lowercase ASCII kebab-case,
  unique within the page. Title-driven ID changes are normal sync work and need
  no separate approval or migration list. The cache is a translation baseline,
  not a source-correctness authority; an ID difference alone is not a blocker.
- Repeated subheadings may use the current English parent section as an ID
  prefix. For example, Parameters and Overview under AmneziaWG V2.0 may use
  amneziawg-v20-parameters and amneziawg-v20-overview; under V3.1 they may use
  amneziawg-v31-parameters and amneziawg-v31-overview. These are valid contextual
  IDs, not source errors. Do not block sync, lengthen visible headings or strip
  a valid prefix merely because the ID is not an exact title-only slug. Update
  affected scoped IDs and references when their English title or parent context
  changes; localized headings copy the complete English ID, prefix included.
- Match old/current sections using full pages and surrounding content. Copy
  current English IDs to localized headings; never derive shared IDs from
  localized titles. Search all languages for inbound anchor links and redirects
  to the affected page and old ID, including files outside the initial cache
  delta. Include necessary localized repairs in the patch. Never use a blanket
  replacement across unrelated pages. Do not preserve old IDs or add aliases
  solely for external bookmarks; unchanged headings need no bulk rewrite.
  Protected localized legal sections keep their wording, placement and IDs.
- If an English ID does not follow its changed title and section context, section mapping is
  ambiguous, or an out-of-scope English link fix remains, report that specific
  source issue instead of editing English. Unresolved broken links prevent
  completion. An aligned ID does not clear pending prose changes.
- Initial missing translated pages, sections, links and updated images within
  the source set are translation work, not reasons to stop before editing.
  Record initial diagnostics, perform the sync, then rerun all checks. Genuine
  unsafe sources or precondition failures still block; unrelated backlog must
  be reported and final errors still prevent completed status. Do not weaken
  checks, add allowlist exceptions or advance the cache to hide pending work.

## Workspace and Git safety {#workspace-and-git-safety}

- The Codex workspace sandbox protects Git metadata. Do not write the Git index, objects, refs, or configuration, request elevated permissions, or try to remove `.git/index.lock`. Do not run `git add`, `git restore`, `git reset`, `git checkout`, `git switch`, `git merge`, or `git apply --index`. Use read-only Git commands for inspection. This scheduled-run restriction overrides the skill's staging instruction: the workflow stages and captures files after Codex exits.
- If an edit must be undone, restore only that unit's specific file from a known snapshot or saved pre-edit bytes. For example, obtain bytes with `subprocess.check_output(['git', 'show', 'HEAD:<path>'])` and write them only after that command succeeds. Do not restore whole language trees or overwrite another unit's work. Newly created files have no HEAD version; remove only files created by that failed unit when abandoning it.
- `translation_delta.py diff` and `mark` do not require a writable Git index. Keep using these repository commands; do not bypass their checks or modify the cache directly.

## Work plan

- Before editing, split the sync into units and write the list in your notes. A unit is one language and a group of its out-of-date English files whose `translation_delta.py diff` output for that language totals at most about 600 changed lines; a larger file is a unit on its own. For a file with no stored English version, count the whole English page.
- Run at most two subagents at a time, and give each one unit: the language, the files, the diff commands, the target-language reference, and the Translation rules below. Do small units yourself, such as typo fixes that need `--no-target-change`.
- Keep a per-unit checklist: language, source files, pending changes, actual edits reviewed, applicable checks, and cache-mark result. Complete the cycle for each unit: translate, inspect the actual diff, run the applicable checks below, fix that unit's errors, then mark only that reviewed unit's existing in-scope sources. Do not start the next unit in that slot until the cycle passes. Another already-running unit may finish independently; only the parent marks cache entries. Whole-site checks come after all units, not instead of completing them.
- For surviving Markdown pages under `docs/<lang>/docs/`, run `python scripts/i18n_check.py <pages> --lang <lang>` with page paths relative to that directory. Do not pass deleted pages, `mkdocs.yml`, overrides, or assets to this page-only command. For a deletion or rename, verify removal of the old localized path, the new page when applicable, and updated inbound links and redirects. For configuration, overrides, and assets, inspect their actual diff and corresponding English paths; `mark` applies its file checks where supported. Use `python scripts/i18n_check.py --lang <lang>` for file/redirect diagnostics, separating errors in the current unit from unfinished units; unrelated pending work does not block that slot. Excluded files such as Downloads and deleted sources are not `mark` inputs. Use only supported repository tooling for stale cache cleanup; report an unsupported cleanup explicitly rather than editing the cache directly. Every remaining diagnostic and cache delta must be resolved before final completion.
- Only you run `translation_delta.py mark`, one unit at a time. Subagents must not run it or edit `.translation-cache.json`, because parallel runs overwrite each other's cache entries.
- If a subagent cannot start, fails, or its unit does not pass the checks, do or fix that unit yourself. A delegation error alone is not a reason to return `failed`.

## Translation

- First produce the English change list in your result, including added, modified, deleted, and renamed source files where applicable.
- Sync `de`, `es`, `fr`, `it`, `ja`, `nl`, `pl`, `sv`, `uk`, and `ko`. Preserve Markdown structure, UI labels, technical values, warnings, and protected localized declarations. Synchronize current English links, images and title-driven heading IDs; do not preserve stale localized values when the source changes them.
- Translate only changed portions of existing pages. Read the full English and localized pages and nearby terminology before editing.
- Use the old-to-current English diff to understand the change, then apply its meaning to the current localized page. Do not run `git merge-file` or a three-way text merge with old English as the base, a localized page as ours, and new English as theirs. These are different languages, not text branches. Never resolve conflicts by deleting conflict markers with a regex or concatenating both sides. If an attempted edit creates conflicts, recover that unit's file safely and make a targeted semantic edit.
- Locate sections using their shared heading IDs and the actual localized text, not an assumed English title. Before a scripted replacement, verify the intended match count; if no match or an ambiguous match is found, stop that edit and read the target. After every edit, inspect `git diff -- <target-path>` (and the full content of new, untracked files). A successful command or a file write alone is not evidence of a change. Do not report an update unless the resulting content proves it.
- For a new page, translate its full in-scope content for each target language, preserving technical literals and excluding English-only trailing Regulatory Statements. An English copy may be temporary working material, never a finished translation. Finish translating it and pass page checks before marking it. Missing translations, unfinished pages, localized mismatches, and failed replacements are translation work, not English `source_issues`; record unresolved work in `notes` and return a non-completed status if it cannot be finished. Reserve `source_issues` for specific defects in English source material.
- Run `python scripts/i18n_check.py --lang de es fr it ja nl pl sv uk ko` and fix every error in the files you synced.
- Record each sync with `python scripts/translation_delta.py mark <en-file> ... --lang <langs> --model codex`. Do not edit `.translation-cache.json` in any other way. If `mark` refuses a language, fix the reported problem; if it cannot be fixed safely, leave that language unmarked and report it.
- Use `--no-target-change` only for English changes that need no translation change, such as typo fixes, and only with the languages listed explicitly.
- Sections headed `{#declaration-of-conformity}` or `{#safety-information}` exist only in localized pages and have no English counterpart. Keep every such section exactly as it is, including its heading level, text, and position, even when you rewrite or reorder the surrounding page. Before marking a page, check with `git diff` that none of its lines were removed or changed.
- Do not modify English source files in this run. If an English source has an obvious issue, report it with a path, location, problem, suggested correction, and whether it blocks translation.
- Do not commit or push. Leave the translated files and cache changes in the working tree for the workflow to validate and submit.

## Validation

Finish every unit before final validation. Run `python scripts/i18n_check.py` and `python scripts/anchors.py check`; both must report no errors. Run strict MkDocs builds for all ten localized languages using their normal `mkdocs.yml` files. Run `python scripts/translation_delta.py --fail-on-delta --json` and require no remaining delta. Remove generated `docs/<lang>/site` directories after the builds. Inspect the final diff and new files for unrelated churn, mixed-language fragments, untranslated placeholders, broken links or anchors, malformed Markdown, missing localized pages, and stale cache entries. Do not turn initial diagnostics into a source blocker or stop merely because work remains: fix the affected units and rerun checks. Do not suppress failed checks or use `--no-target-change` to hide unfinished work. Set `validation.passed` to true only when all final checks and builds actually pass; list failed or unrun checks and unfinished units in `notes` otherwise.

Return only JSON matching `.github/codex/translation-output.schema.json`. Set `status` to `completed` when the sync and builds finish, `no_changes` when no edits were needed, `blocked` when a precondition or a blocking source issue prevents a safe sync, and `failed` when an unexpected operation fails.
