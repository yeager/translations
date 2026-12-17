# Read the Docs Swedish row review

- Release eligibility verified: Read the Docs `2026.12.15` ([release](https://github.com/readthedocs/readthedocs.org/releases/tag/2026.12.15)).
- Transifex resource: `o:readthedocs:p:readthedocs:r:readthedocs`.
- Fresh API inventory: 1,219 rows, 0 empty targets.
- Individually reviewed: 251/1,219; 968 remain. This includes 51 prior rows with API-readback evidence and 200 reviewed in batches 001–004.
- Batches 001–004: 121 corrections are confirmed in the live API; all 200 new rows read back exactly. Batch 004 had 24 proposed corrections already present in the live targets; no additional API writes were needed.
- QA: l10n-lint 0 errors/warnings; terminal punctuation 0 mismatches; svlang writing rules and anglicism checks clean. Hunspell hits are markup, variables and technical terms.
- Reviewer flags were not changed.
- TMX is consolidated at the root of `yeager/swedish-tm`; the audit evidence is stored alongside this README.

Coverage is tracked in `review-progress.json`, with row-level decisions and API readbacks in the batch files.
