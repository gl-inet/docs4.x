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
`pull_request_target` workflow executes tools from the trusted workflow SHA, so its own
installation PR cannot test the new implementation from its unmerged head.
Existing `pr-review.yml` remains read-only. After a branch update, this workflow
explicitly checks and reviews the exact published SHA.

The workflow handles opened, synchronized, reopened and ready-for-review PRs,
plus label changes for pilot operation. It skips drafts and fork PRs. Both
the event sender and a human rerun actor must currently have write, maintain or
admin permission. `github-actions[bot]` is admitted only for verified
automation events. No changes are pushed to the default branch.

## Built-in identity and permissions {#built-in-identity-and-permissions}

Reuse `github-actions[bot]` through the job's `GITHUB_TOKEN`. There is no custom
App, installation, private key, personal token, App ID or bot-name variable.
The workflow requests narrowly scoped job permissions:

| Permission | Access | Purpose |
| --- | --- | --- |
| Contents | Read and write | Create blobs, trees, commits and fast-forward the PR branch |
| Checks | Read and write | Store reports and explicit final-SHA results |
| Actions | Read | Verify source runs and download immutable provenance artifacts |
| Pull requests | Read | Read PR metadata, commits and reviews |
| Issues | Read | Read explicit human pair decisions in PR comments |
| Metadata | Read | Identify repository and collaborator permissions |

Only the isolated publishing job receives `contents: write`; neither model job
receives it. Build/structure/content validation uses trusted scripts, hooks,
templates and dependencies. The publishing and final-check jobs use no OpenAI
environment or model credentials. Do not grant branch-protection bypass.

Keep the existing model settings and optionally set the rollout variable:

| Name | Location | Value |
| --- | --- | --- |
| `RELATED_ARTICLES_MODE` | Repository variable | Initially `report` |
| `OPENAI_API_KEY` | Existing `OpenAI` secret | Model credential |
| `CODEX_RESPONSES_API_ENDPOINT` | Existing `OpenAI` secret | Existing configured gateway |

An absent mode defaults to `report`; it analyzes and publishes a check/report
without changing the branch. Repository/organization policy must allow the
requested job permissions. Environment approval rules, when configured, still
apply to model jobs. Installing the code does not enable automatic writing.

An isolated `report_comment` job also creates one `github-actions[bot]` report
in the original PR's Conversation and updates that same comment on later runs.
It receives `issues: write`, no contents-write permission or model credentials.
The comment shows both articles, evidence, reading benefits, applicability and
a link to the run/artifacts. Failed validation is clearly marked incomplete;
an outdated run cannot replace the report for a newer PR head.

In report mode the comment is advisory, not an inline code suggestion. Reviewers
must have the maintainer apply the bilateral `related-result/changes.patch` or
edit both files, commit the changes, and then merge the PR. Merging alone does
not apply the proposed patch. Human comments and the original PR description
are never overwritten. A report comment is not provenance or approval.

## Rollout and verification {#rollout-and-verification}

1. Merge the reviewed implementation PR with `RELATED_ARTICLES_MODE=report`.
2. Open an authorized same-repository test PR with a real, relevant change in
   an allowed article. Inspect the complete input catalog, relationship quotes,
   two reading directions and applicability in the artifacts. A seeded fixture
   or mocked model is not a substitute for this live analysis.
3. Check that model analysis, independent patch validation and report checks
   complete. Confirm that report mode does not modify the PR branch.
4. Set mode to `labelled`, create the `related-articles-write` label, and apply
   it to the test PR. Only labeled PRs may receive bot commits.
5. Verify that the bot commit has the analyzed head as its sole parent, contains
   only the planned related-article blocks, and updates the original PR. Verify
   that an immutable provenance artifact exists before branch publication.
   Check `final_checks`, `final_review`, and `final_review_report` in the same
   run, including `structure`, `build`, and `content` results attached to the
   published SHA. If a verified robot-only event runs, it must not generate a
   second maintenance commit.
6. Test a concurrent author update, an explicit rejection, an author removal of
   a generated entry, and a renamed/deleted target. Check that manual links are
   preserved and obsolete work cannot overwrite the updated branch.
7. After the pilot passes, set mode to `write` for eligible PRs generally.

Allowed modes are `off`, `report`, `labelled`, and `write`; an absent variable
defaults to `report`. Label removal and mode changes are checked again before
publishing. On an in-flight run, set `off` and cancel the run to stop publishing.
Changing a variable alone does not start a new run.

The deployment is complete only after the live model call, built-in token publication,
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

Removing or editing an exact workflow-created entry is also protected: its pair is
blocked rather than immediately recreated. Historical/manual entries never
become workflow-owned merely because they match a suggested link. Confirmed obsolete
relations can remove only exact entries owned by this workflow, preserving any manual
counterpart. Verified renames/redirects require acceptance of the new pair;
deleted/out-of-scope targets allow cleanup of surviving owned references.
Network failures and uncertain compatibility do not justify removal.

Many workflows share `github-actions[bot]`, so the bot name and check name are
not sufficient authority. State is stored in immutable
`related-provenance-pr-<PR>-attempt-<attempt>` artifacts retained for 90 days
(subject to repository retention policy). A `Related Articles` Check references
the exact run, attempt and artifact ID. Recovery verifies GitHub API metadata:
repository, workflow path, `pull_request_target` event, source SHA on trusted
base history, artifact name/run binding, PR identity and output SHA on current
ancestry. Check text must exactly match that artifact's state. An artifact from
another workflow or a similarly named bot comment cannot authorize ownership.
After expiration, deletion or a force-push that disconnects history, unknown
existing entries are treated as manual and cannot be automatically removed.
State limits or ambiguous blocks stop/defer changes rather than expanding scope.

Publication is two-phase: stage Git objects and provenance, upload the immutable
artifact without overwrite, then independently verify the uploaded record and
remote commit tree before fast-forwarding the original branch. Upload or
verification failure leaves the branch unchanged.

## Explicit checks after publication {#explicit-checks-after-publication}

`GITHUB_TOKEN` updates do not reliably start unattended follow-up workflows:
ordinary push events are suppressed and some PR runs can require approval.
Therefore publication returns its actual output SHA and changed flag to direct
downstream jobs; it does not dispatch a new run or recursively invoke maintenance.

`final_checks` uses trusted structure/content scripts in an isolated snapshot
and strict trusted-config builds for changed languages. It publishes separate
`structure`, `build` and `content` Check Runs on the exact bot commit, with
per-check logs. Report-only grammar is skipped without a LanguageTool server.
`final_review` invokes the existing read-only model review and
`final_review_report` independently validates and publishes findings only while
that SHA is still the current PR head. Reviews remain report-only. No-change and
report-mode runs do not duplicate these jobs. Existing standalone checks/review
workflows continue to handle ordinary human PR events.

## Failures and recovery {#failures-and-recovery}

- Artifacts `related-input` and `related-result` are retained for 30 days.
  Inspect the report and `validation.txt`; missing validation never counts as a
  passed build. Reports retain the planned bilateral evidence.
- A changed head/base, closed PR, permission loss, label removal or failed
  validation stops branch publication. Recompute from the new snapshot.
- An uncertain API update is inspected before retrying. Reruns must not blindly
  duplicate commits. Ref updates always use `force=false`.
- Disabling the workflow stops future maintenance actions.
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
