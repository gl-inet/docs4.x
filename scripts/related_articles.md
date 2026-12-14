# Router Related Articles automation {#router-related-articles-automation}

The workflow maintains reciprocal links for the English FAQ, Tutorials, and
Interface Guide in `gl-inet/docs4.x`. It analyzes immutable PR documents,
generates a restricted patch, validates it without credentials, and optionally
updates the original PR branch. People review and merge the PR.

## Files and execution {#files-and-execution}

- Skill: `.agents/skills/glinet-related-articles/`.
- Workflow: `.github/workflows/related-articles.yml`.
- Trusted policy, prompt, and output schema: `.github/codex/related-articles*`
  and `.github/codex/prompts/related-articles.md`.
- Implementation and regression tests: `scripts/related_articles.py` and
  `scripts/tests/test_related_articles.py`.

Install these files through a reviewed PR before testing event execution. The
`pull_request_target` workflow executes tools from the PR base SHA, so its own
installation PR cannot test the new implementation from its unmerged head.
Existing `pr-review.yml` remains read-only. Normal PR checks run on the final
App commit independently of this workflow's validation.

The workflow handles opened, synchronized, reopened and ready-for-review PRs,
plus label changes for pilot operation. It skips drafts and fork PRs. Both
the event sender and a human rerun actor must currently have write, maintain or
admin permission. The configured App is admitted only for its verified
automation events. No changes are pushed to the default branch.

## Administrator setup {#administrator-setup}

Register an organization-owned GitHub App, for example `GL.iNet Docs Related`,
and install it for **only** `gl-inet/docs4.x`. Disable webhooks; this integration
uses Actions, not an external webhook service. No OAuth callback is needed.

Grant these repository permissions:

| Permission | Access | Purpose |
| --- | --- | --- |
| Contents | Read and write | Create blobs, trees, commits and fast-forward the PR branch |
| Checks | Read and write | Store reports and App-owned provenance on exact commits |
| Pull requests | Read | Read PR metadata, commits and reviews |
| Issues | Read | Read explicit human pair decisions in PR comments |
| Metadata | Read | Identify repository and collaborator permissions |

Do not grant branch-protection bypass. Create the App private key and save it
directly as an Actions secret in the existing `OpenAI` environment; do not
paste private keys into chat, repository files or workflow logs.

Configure repository variables and the environment secret:

| Name | Location | Value |
| --- | --- | --- |
| `RELATED_ARTICLES_APP_ID` | Repository variable | Numeric App ID, not installation ID |
| `RELATED_ARTICLES_BOT` | Repository variable | Exact App bot login, such as `app-slug[bot]` |
| `RELATED_ARTICLES_MODE` | Repository variable | Initially `report` |
| `RELATED_ARTICLES_APP_PRIVATE_KEY` | `OpenAI` environment secret | Generated PEM private key |
| `OPENAI_API_KEY` | Existing `OpenAI` secret | Model credential |
| `CODEX_RESPONSES_API_ENDPOINT` | Existing `OpenAI` secret | Existing configured gateway |

An administrator must approve App installation if organization policy requires
it. A repository write role alone does not provide organization ownership or
repository administration. Inspect the environment's approval rules separately;
an approval requirement intentionally pauses every protected run.

Without App configuration, report-mode analysis and patch artifacts can still
run; the publish job is skipped. No persistent App-owned provenance is available
until setup completes. Do not enable automatic writing without all three App
settings. Installation does not merge the implementation PR or enable writing.

## Rollout and verification {#rollout-and-verification}

1. Merge the reviewed implementation PR with `RELATED_ARTICLES_MODE=report`.
2. Open an authorized same-repository test PR with a real, relevant change in
   an allowed article. Inspect the complete input catalog, relationship quotes,
   two reading directions and applicability in the artifacts. A seeded fixture
   or mocked model is not a substitute for this live analysis.
3. Check that model analysis, independent patch validation and report checks
   complete. Confirm that report mode does not modify the PR branch.
4. Set mode to `labelled`, create the `related-articles-write` label, and apply
   it to the test PR. Only labeled PRs may receive App commits.
5. Verify that the App commit has the analyzed head as its sole parent, contains
   only the planned related-article blocks, and updates the original PR. Verify
   that subsequent maintenance skips the verified robot-only event while normal
   documentation checks and read-only review run on the new SHA.
6. Test a concurrent author update, an explicit rejection, an author removal of
   a generated entry, and a renamed/deleted target. Check that manual links are
   preserved and obsolete work cannot overwrite the updated branch.
7. After the pilot passes, set mode to `write` for eligible PRs generally.

Allowed modes are `off`, `report`, `labelled`, and `write`; an absent variable
defaults to `report`. Label removal and mode changes are checked again before
publishing. On an in-flight run, set `off` and cancel the run to stop publishing.
Changing a variable alone does not start a new run.

The deployment is complete only after the live model call, App authentication,
original-branch write, robot-event deduplication, and final-SHA CI have all been
observed. Record PR/run URLs and SHAs. Local tests do not establish these facts.

## Human decisions and stale links {#human-decisions-and-stale-links}

In a PR comment or review body, an authorized human can put a command on its
own line using two actual repository-relative document paths:

```text
related-articles: reject `docs/en/docs/interface_guide/example.md` `docs/en/docs/faq/example.md`
related-articles: allow `docs/en/docs/interface_guide/example.md` `docs/en/docs/faq/example.md`
```

These are format examples, not real article paths. Commands are read on the
next PR/label event or authorized rerun; arbitrary comments do not start costly
model jobs. Reviews, comments and article prose are otherwise untrusted data.
`reject` prevents future additions of that unordered pair in this PR. `allow`
explicitly releases that block but still requires current semantic acceptance.
It does not force a link or restore ownership of a human-edited entry.

Removing or editing an exact App-created entry is also protected: its pair is
blocked rather than immediately recreated. Historical/manual entries never
become App-owned merely because they match a suggested link. Confirmed obsolete
relations can remove only exact entries owned by the App, preserving any manual
counterpart. Verified renames/redirects require acceptance of the new pair;
deleted/out-of-scope targets allow cleanup of surviving owned references.
Network failures and uncertain compatibility do not justify removal.

State is stored in completed `Related Articles` Checks owned by the configured
App, tied to this PR and an ancestor commit. Model artifacts and unsigned PR
content cannot authorize ownership. After a force-push that disconnects history,
or when provenance is missing, unknown existing entries are treated as manual.
State limits or ambiguous blocks stop/defer changes rather than expanding scope.

## Failures and recovery {#failures-and-recovery}

- Artifacts `related-input` and `related-result` are retained for 30 days.
  Inspect the report and `validation.txt`; missing validation never counts as a
  passed build. Reports retain the planned bilateral evidence.
- A changed head/base, closed PR, permission loss, label removal or failed
  validation stops branch publication. Recompute from the new snapshot.
- An uncertain API update is inspected before retrying. Reruns must not blindly
  duplicate commits. Ref updates always use `force=false`.
- Revoking the App key or disabling the workflow stops future App actions.
  To undo a prior write, revert its commit in the PR, preserving author changes;
  do not reset the branch or bypass protection.
- New executable build configuration is not run under this workflow. Review it
  separately and establish a new trusted baseline before automated writing.

## Local checks {#local-checks}

Use a compatible Python environment with `requirements.txt`, codespell and
jsonschema installed. Run:

```text
python -m unittest discover -s scripts/tests
python scripts/anchors.py check
python scripts/i18n_check.py
```

The workflow installs dependencies from the trusted checkout, never from the PR
data snapshot. The isolated validator exports proposed Markdown with trusted
theme/configuration and hooks; it never executes PR scripts, plugins or templates.
