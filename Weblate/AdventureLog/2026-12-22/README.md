# AdventureLog Swedish status check — 2026-12-22

## Activity and release

- Latest GitHub release checked: [v0.14.0](https://github.com/seanmorley15/AdventureLog/releases/tag/v0.14.0), published 2026-11-24. The project is active and within the 24-month release window.
- Swedish project statistics: 2,480/2,480 translated, 0 fuzzy. The project has `web-app` and `glossary` components.

## Component checks

- `web-app`: current component statistics show 2,479/2,479, 0 fuzzy, 21 failing checks, last change 2026-12-20. The complete Swedish file and QA report are archived from the review on 2026-12-20, which is within the no-duplicate window. No existing strings were re-reviewed or changed. The single project-level extra string is in the glossary component.
- `glossary`: 1/1 translated, 0 fuzzy, 0 failing checks; last changed 2026-12-07. The current Swedish TBX contains one entry where source and target both read `Mine&civil`. No reliable user-facing context was found in the repository code search, so the existing text was not changed speculatively. The English translation file endpoint returns 404; the source English term is present in the downloaded Swedish TBX.
- Component workflow endpoints returned 404. Glossary policy is `effective_new_lang=none`; it already has a Swedish file, so no activation was needed.

## No duplicate work

A prior full `web-app` review exists at `../2026-12-20-adventurelog-web-app/` and in `github-sync/translations/AdventureLog/`. Current API statistics confirm that review is already complete and there are no fuzzy or untranslated strings. No upload was made in this follow-up.

The full current Swedish web-app file was downloaded once during this status check; no English file or additional full export was fetched. API inventory, component statistics, release data, and the glossary TBX export are included in this folder.
