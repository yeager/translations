# Read the Docs Swedish row review

- Release eligibility verified: Read the Docs `2026.12.15` ([release](https://github.com/readthedocs/readthedocs.org/releases/tag/2026.12.15)).
- Transifex resource: `o:readthedocs:p:readthedocs:r:readthedocs`.
- Fresh API inventory: 1,219 rows, 0 empty targets.
- Individually reviewed: 201/1,219; 1,018 remain. This includes 51 prior rows with API-readback evidence and 150 reviewed in batches 001–003.
- Batches 001–003: 47 corrections submitted and confirmed; all 150 rows read back from API.
- QA: l10n-lint 0 errors/warnings; terminal punctuation 0 mismatches; svlang writing rules clean. The only svlang anglicism hit is the source identifier `{feature.value}`; Hunspell hits are markup, variables and technical terms.
- Reviewer flags were not changed.
- TMX is consolidated at the root of `yeager/swedish-tm`; the audit evidence is stored alongside this README.

Coverage is tracked in `review-progress.json`, with row-level decisions and API readbacks in the batch files.
