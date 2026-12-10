# QGIS Desktop 4.4: review of new Swedish strings

Date: 2026-12-11  
Transifex project: `o:qgis:p:QGIS`  
Resource: `o:qgis:p:QGIS:r:release-4_4-qgis-application`

## Result

The live resource contained 36,523 Swedish translation records, of which 38
were empty. All 38 were translated and submitted through the Transifex API.
Every target was fetched again and matched the submitted text exactly. The
resource language statistics then reported 36,523 translated strings out of
36,523 and zero untranslated strings.

The API's `reviewed` flag remains false on these records. The API account could
submit translations but did not mark them as reviewer-approved; the language
review and exact API readback are recorded here separately.

## Review and verification

- Checked the local QGIS Swedish catalog and `sv-qgis.tmx` before translating.
  Existing exact-match translations informed repeated UI labels; terminology
  and technical identifiers were kept consistent.
- `format-check.json`: all 38 entries retain their source placeholders and
  newline counts.
- `l10n-lint`: zero errors and zero warnings. The numeric-range rule was
  disabled for the catalog because one untranslated geometry sample contains
  negative coordinates and is code-like data, not a Swedish number range.
- `svlang skrivregler`: no writing-rule findings.
- `svlang svengelska`: no anglicisms found.
- `svlang check`: naturalness score 10/10. Its unusual-word notices and
  Hunspell's unknown-word list contain product names, API/field identifiers,
  and numeric geometry data (QGIS, WebEngine, PDF4Qt, OpenGL, Arcade,
  `valueExpression`, `qgis_html_to_pdf`, `WAYLAND_DISPLAY`, `LineString`, and
  coordinate values); these are not Swedish spelling corrections.
- `msgfmt --check`: passed.

## Saved artifacts

- `live-rows.json.gz`: compressed snapshot of the fetched Swedish catalog.
- `review-proposal.json`: source strings, targets and Transifex IDs.
- `reviewed-38.sv.po`: review catalog.
- `pre-upload-readback.json`, `readback.json`, and `stats-after.json`: API
  preflight, exact readback and final resource counts.
- `format-check.json`, `l10n-lint.json`, `svlang-*.txt`, and
  `hunspell-unknown.txt`: QA evidence.
- `sv-transifex-qgis-desktop-4.4-20261211.tmx`: resource-specific TMX, saved at
  the root of `yeager/swedish-tm`.
- The reviewed targets were also added to `sv-transifex-reviewed.tmx` and
  `sv-qgis.tmx`. Existing QGIS exact-source records were updated in place.
- `fetch-current.py`, `make-proposal.py`, `build-po.py`, `apply-review.py`, and
  `update-tmx.py` record the retrieval, preparation, API submission and TMX
  update steps.
