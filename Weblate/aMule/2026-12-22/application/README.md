# aMule Swedish review — 2026-12-22

## Component and release

- Weblate project: `amule`; Swedish component: `amule-application` (Application).
- Current component inventory: 9 components. Application is available; `application-man-pages` has no Swedish translation; the website components and Web UI have no proposed edits in this batch.
- Latest upstream release checked: aMule 3.2.0, 2026-10-28: https://amule-org.github.io/blog/amule-3-2-0
- Prior relevant full Swedish review was 2026-09-19, more than three months before this review.

## Statistics and submission

- Before: 2,413/2,413 translated, 0 fuzzy. 58 failing checks.
- After: 2,413/2,413 translated, 0 fuzzy. 40 pending suggestions; the translation totals did not change.
- Reviewed: 40 existing translations corrected; 0 new untranslated strings.
- A PO file upload was queued through the API. Weblate matched all 40 rows but skipped them, so the task did not update any target.
- Direct unit PATCH was blocked with HTTP 403: only reviewers can change approved strings. The 40 reviewed targets were therefore submitted as Weblate suggestions through the API. All 40 suggestions were read back and matched; they have 0 votes and are not yet active translations.
- Blocker: a Weblate reviewer must approve the suggestions. The currently available Secret Service credential cannot approve its own suggestions, and no separate reviewer credential was available during this session.

## Validation

- `msgfmt --check`: reconstructed full PO and 40-string delta both passed.
- `l10n-lint --language sv` (without `--gtk`): delta has 0 errors and 4 punctuation/boundary warnings on two strings. The source UI messages omit final punctuation while Swedish sentences include it. Full-file findings include unrelated pre-existing issues; see `application-full-lint.json`.
- `svlang` writing rules and anglicism checks: clean for the delta.
- `hunspell-sv`: remaining flags are project names/identifiers (`aMule`, `ED2KLinks`, `I.C.H.`, `nodes.dat`, `eD2k`, `search`) and the technical compound `OpCode-bearbetningsfel`; no ordinary Swedish spelling error remains in the delta.
- Custom comparisons: placeholders, newlines, markup, accelerator counts and plural form counts all pass for the 40 changed entries (`application-delta-structure.json`).
- aMule TBX exact-source lookup: 19 matches. Existing TBX entries included several defects corrected here, so the old TBX suggestions were not accepted automatically (`application-tbx-audit.json`).
- `swedish-tm`: 35 exact-source hits were inspected as historical context only, not accepted automatically (`application-swedish-tm-hits.json`).
- Source context was checked against the aMule 3.2.0 code for the reviewed changes.

## Reconstructed server snapshot

The Weblate PO file download was stale compared with the API units (it showed 314 empty active entries and 174 fuzzy flags, while the API reported all 2,413 translated and 0 fuzzy). The local server snapshot was reconstructed from the current API units and used as the review baseline. Files are retained here, including original download, API unit snapshot, source POT, reviewed PO, delta PO, validations, changes, upload response, task response and suggestion readbacks.
