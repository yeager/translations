# Read the Docs Swedish row review

- Release eligibility verified: Read the Docs `2026.12.15` ([release](https://github.com/readthedocs/readthedocs.org/releases/tag/2026.12.15)).
- Transifex resource: `o:readthedocs:p:readthedocs:r:readthedocs`.
- Fresh API inventory: 1,219 rows, 0 empty targets.
- Individually reviewed: 801/1,219; 418 remain. This includes 51 prior rows with API-readback evidence and 750 reviewed in batches 001–015.
- Batches 001–015: 337 reviewed corrections are present in live API targets; all 750 new rows read back exactly.
- QA: l10n-lint 0 errors/warnings; terminal punctuation 0 mismatches; svlang writing rules clean. Anglicism hits are preserved code identifiers: `{feature.value}` and `<em>setup.py install</em>`. Hunspell hits are markup, variables and technical terms.
- Reviewer flags were not changed.
- TMX is consolidated at the root of `yeager/swedish-tm`; the audit evidence is stored alongside this README.

Coverage is tracked in `review-progress.json`, with row-level decisions and API readbacks in the batch files.
