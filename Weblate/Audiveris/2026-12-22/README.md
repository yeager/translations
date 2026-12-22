# Audiveris Swedish localization — 2026-12-22

## Component and release

- Weblate project/component: `audiveris/globalmessages` (GlobalMessages), source English, Java `.properties`, branch `development`.
- Latest upstream release checked: **5.11.0**, published 2026-07-11; within the 24-month activity window. Development branch head checked at `bf3eb149e5a83222e2d33f5bdde103e596b38da2`, committed 2026-12-17.
- Before review: 308 English strings; Swedish component absent. Project policy `effective_new_lang=add`, component unlocked. Weblate workflow endpoint returned 403; project instruction says maintainer agreed to try Weblate.
- After upload: Swedish 308/308 translated (100%), 0 fuzzy. 308 new strings; 0 corrections to pre-existing Swedish (there was no Swedish translation).

## Files

- `en-globalmessages.properties`: full English source downloaded once before the component review.
- `sv-globalmessages.properties`: complete reviewed Swedish properties file.
- `GlobalMessages_sv.po`: API-compatible import representation used because Weblate's native `.properties` upload reported all 308 keys as unknown.
- `delta-final.po`: final two-string delta for terminology refinements after initial import.
- `source-entries.json`, `translation-map.json`: extracted source/key data and complete reviewed mapping.
- `component-globalmessages.json`, `statistics-globalmessages.json`, `workflow-globalmessages.json`, `sv-probe-globalmessages.json`, `components.json`, `project-languages.json`, `project-statistics.json`, `project.json`, `release.json`, `development-head.json`: inventory, workflow, and release evidence captured before upload.
- `server-units-readback.json`, `statistics-after.json`, `server-verification.json`, `upload-response.json`, `upload-po-response.json`, `delta-upload-response.json`: API upload and readback records. The native properties upload accepted 0; the PO import accepted 308, then a 2-string delta was accepted. Final readback matches all 308 keys/source/target values exactly.
- `tm-exact-candidates.json`, `tm-review.md`, `tbx-review.md`: TM and TBX checks.
- `lint-equivalent.po`, `l10n-lint.json`, `hunspell-input.txt`, `hunspell-unknown.txt`, `hunspell-exceptions.md`, `validate.py`: format/lint/spelling/custom structural validation.
- `source-context.md` and `source-excerpts.txt`: code and neighboring locale context reviewed.
- `.gitleaksignore`: two documented generic-api-key false positives from keys `non.recognized.bpm` and `non.recognized.bpm2` in the public source catalog; no secret values were present.

## Validation

- `msgfmt --check` passes on the PO equivalent used for import.
- `l10n-lint` ran without `--gtk`: 0 errors, 0 warnings; only informational boundary differences where Swedish reorders a placeholder or changes natural sentence boundaries.
- Custom `.properties` parsing confirms all 308 keys, no blanks, and exact `{n}` placeholders, HTML tags, URLs, and intentionally preserved trailing spaces.
- Hunspell `sv_SE` flags are listed and justified in `hunspell-exceptions.md`; no ordinary misspellings remain.
- TM suggestions were never accepted automatically. Music terms checked against the reviewed MuseScore TBX.
- Final Weblate API readback: 308/308 source/key/target matches, no fuzzy strings; uploaded stats 308 translated, 100%.

## Blockers

The `glossary` component has 0 source strings in every language and `effective_new_lang=none`; it has no Swedish translation and cannot accept a new language. It was checked and left untouched because there is no content to translate. For `globalmessages`, workflow status remains unavailable through the API (403). Weblate permitted Swedish creation by project policy, but repository-side commit/push behavior is still unverified.
