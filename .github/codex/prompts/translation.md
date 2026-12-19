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

## Work plan

- Before editing, split the sync into units and write the list in your notes. A unit is one language and a group of its out-of-date English files whose `translation_delta.py diff` output for that language totals at most about 600 changed lines; a larger file is a unit on its own. For a file with no stored English version, count the whole English page.
- Run at most two subagents at a time, and give each one unit: the language, the files, the diff commands, the target-language reference, and the Translation rules below. Do small units yourself, such as typo fixes that need `--no-target-change`.
- When a subagent finishes, review the unit's diff, run `python scripts/i18n_check.py --lang <lang> <pages>`, and mark the unit before you hand out the next one.
- Only you run `translation_delta.py mark`, one unit at a time. Subagents must not run it or edit `.translation-cache.json`, because parallel runs overwrite each other's cache entries.
- If a subagent cannot start, fails, or its unit does not pass the checks, do or fix that unit yourself. A delegation error alone is not a reason to return `failed`.

## Translation

- First produce the English change list in your result, including added, modified, deleted, and renamed source files where applicable.
- Sync `de`, `es`, `fr`, `it`, `ja`, `nl`, `pl`, `sv`, `uk`, and `ko`. Preserve Markdown structure, UI labels, technical values, warnings, and protected localized declarations. Synchronize current English links, images and title-driven heading IDs; do not preserve stale localized values when the source changes them.
- Translate only changed portions of existing pages. Read the full English and localized pages and nearby terminology before editing.
- Run `python scripts/i18n_check.py --lang de es fr it ja nl pl sv uk ko` and fix every error in the files you synced.
- Record each sync with `python scripts/translation_delta.py mark <en-file> ... --lang <langs> --model codex`. Do not edit `.translation-cache.json` in any other way. If `mark` refuses a language, fix the reported problem; if it cannot be fixed safely, leave that language unmarked and report it.
- Use `--no-target-change` only for English changes that need no translation change, such as typo fixes, and only with the languages listed explicitly.
- Sections headed `{#declaration-of-conformity}` or `{#safety-information}` exist only in localized pages and have no English counterpart. Keep every such section exactly as it is, including its heading level, text, and position, even when you rewrite or reorder the surrounding page. Before marking a page, check with `git diff` that none of its lines were removed or changed.
- Do not modify English source files in this run. If an English source has an obvious issue, report it with a path, location, problem, suggested correction, and whether it blocks translation.
- Do not commit or push. Leave the translated files and cache changes in the working tree for the workflow to validate and submit.

## Validation

Run `python scripts/i18n_check.py` and `python scripts/anchors.py check`; both must report no errors. Run strict MkDocs builds for all ten localized languages using their normal `mkdocs.yml` files. Remove generated `docs/<lang>/site` directories after the builds. Inspect the final diff for unrelated churn, mixed-language fragments, broken links or anchors, malformed Markdown, missing localized pages, and stale cache entries.

Return only JSON matching `.github/codex/translation-output.schema.json`. Set `status` to `completed` when the sync and builds finish, `no_changes` when no edits were needed, `blocked` when a precondition or a blocking source issue prevents a safe sync, and `failed` when an unexpected operation fails.
