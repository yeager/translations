# GitLab Swedish localization review — 2026-12-19

## Component and release

- Crowdin project **GitLab** (`288872`), component `gitlab.pot` (`16`), source `/master/locale/gitlab.pot`.
- Component active; no project or component workflow lock.
- Latest release checked before review: **GitLab 19.7**, released 2026-12-17. [Official release notes](https://docs.gitlab.com/releases/19/gitlab-19-7-released/) · [GitLab What's New](https://about.gitlab.com/whats-new/).
- Full current source and Swedish translation snapshots were downloaded once on 2026-12-19 and stored with their API pages.

## Crowdin status

| | Before | After |
|---|---:|---:|
| Swedish strings translated | 37,702 / 37,887 (99%) | 37,887 / 37,887 (100%) |
| Swedish words translated | 285,099 / 286,800 | 286,800 / 286,800 |
| Previously approved strings | 411 | 411 |
| Existing QA failures | 427 | 427 |

Added **185 new strings** (190 singular/plural forms). Submitted **1,539 correction suggestions** across 1,463 existing strings, including removal of Crowdin namespace metadata that had leaked into visible Swedish text and a small set of clear translation, grammar, punctuation and placeholder fixes. All **1,729 forms** were read back by translation ID and matched the reviewed text exactly. New strings are active; existing corrections remain suggestions and are not approved automatically.

Crowdin's pre-upload QA endpoint reported **0 issues** for the submitted forms. The 427 QA failures shown after the upload were already present before it; the count did not increase.

## Local review and validation

- Reviewed all 185 untranslated strings and every changed existing form. No context prefix before `|` is included in visible translations.
- GitLab terminology, Swedish TM candidates and TBX were reviewed manually; uncertain TM matches were not adopted automatically.
- `msgfmt --check --check-format`: delta and full PO passed.
- `l10n-lint` without `--gtk`: delta 0 errors / 8 documented warnings; full file 0 errors / 295 warnings. The 8 delta warnings are required `!%{iid}` and `:%{name}:` syntax plus invariant Swedish plurals `arkiv` and `fynd`.
- Custom placeholder, plural-form, markup and URL comparison: 1,648 changed strings, 0 mismatches.
- Hunspell exceptions are documented in `spelling-exceptions.md`; `svlang` found 0 writing-rule issues.
- Crowdin QA: 0 findings for the submitted forms.

## Pending review

GitLab maintainers need to approve or reject the 1,539 correction suggestions. The 427 pre-existing QA failures are unchanged.

See `postupload-report.json`, `upload-receipts.json`, `review-diff.json`, `validation-summary.json`, and `artifact-checksums.json` for machine-readable details.
