# Read the Docs Swedish row review

- Release eligibility verified: Read the Docs `2026.12.15` ([release](https://github.com/readthedocs/readthedocs.org/releases/tag/2026.12.15)).
- Transifex resource: `o:readthedocs:p:readthedocs:r:readthedocs`.
- Fresh API inventory: 1,219 rows, 0 empty targets.
- Individually reviewed: 1,051/1,219; 168 remain. This includes 51 prior rows with API-readback evidence and 1,000 reviewed in batches 001–020.
- Batches 001–020: 434 reviewed corrections are present in live API targets; all 1,000 new rows read back exactly.
- QA: l10n-lint has 0 errors/warnings; batch 016 suppresses the number-range-dash rule because it falsely flags the protected Google Analytics code identifier `UA-22345342-1`. Terminal punctuation has 0 mismatches; svlang writing rules are clean. Anglicism hits are preserved code identifiers: `{feature.value}` and `<em>setup.py install</em>`. Hunspell hits are markup, variables and technical terms.
- Reviewer flags were not changed.
- TMX is consolidated at the root of `yeager/swedish-tm`; the audit evidence is stored alongside this README.

Coverage is tracked in `review-progress.json`, with row-level decisions and API readbacks in the batch files.
