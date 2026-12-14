# Terminology and tool evidence: Nextcloud `memegen`

Reviewed 2026-12-14. The complete resource is 16 rows; row-level decisions and exact Transifex readback are recorded in `memegen-reviewed.json` and `memegen-live-final.json`.

## `meme` / `mem`

The Swedish Institute for Language and Folklore (Isof) recommends **mem** as the Swedish spelling and says it can be used as a compound prefix. Isof gives **ett mem** as the predominant grammatical gender, lists both **memet** and **memen** as definite forms, and explicitly accepts both plural forms **memer** and **memes**. Source: [Isof, “Skriver man meme eller mem?”](https://frageladan.isof.se/faqs/30639).

Accordingly, this resource uses `mem` in singular and compounds (`Memegen-mem`, `Memegen-memväljare`, `memmall`) and retains the already idiomatic plural `memer` (`Memegen-memer`, `söka efter memer`). The accepted alternatives are not treated as spelling errors. Product/service names `MemeGen` and `Memegen.link` remain unchanged.

## Tool checks

- `swedish-tm`: no earlier exact `meme`/`memes` translation unit was found in the prior Nextcloud TMX or the local Swedish Transifex/Weblate PO corpora. The canonical Nextcloud TMX at the root of `yeager/swedish-tm` has now been updated with all 16 reviewed forms, including the seven corrected targets.
- `swedish-foss-terminology`: the current flat termbank has no exact `meme`, `meme template`, or `memes` entry. No consensus term was inferred from the absence of an entry; Isof is the authoritative evidence for the Swedish spelling and inflection.
- `svlang`: writing rules and Swedish-English checks reported no findings; all 16 target rows scored 10/10 in the naturalness pass.
- `hunspell-sv`: the clean main dictionary recognizes `mem` and its `memer` inflection. It does not recognize the Isof-accepted alternatives `memet` and `memes`; these are recorded as dictionary coverage gaps, not grounds to reject the reviewed translations. Branded names and compounds are expected spell-check exceptions.
- `l10n-lint`: 16 entries checked, 0 errors, 0 warnings. Placeholder audit: 0 mismatches. PO syntax check (`msgfmt --check`) passed.

## Result

All 16 live rows have an individual decision. Seven target changes were submitted and read back exactly through the Transifex API; the other nine were retained. No empty target, source/target drift, placeholder mismatch, or change to Transifex reviewed/proofread flags was found. Full figures are in `memegen-final-reconciliation.json`.
