# AkiZip — Weblate preflight blocker (2026-12-22)

## Project and release check

- Upstream: https://github.com/AkiZip/AkiZip
- Latest official release checked: **0.4.4**, 2026-10-30, within the requested 24-month activity window: https://github.com/AkiZip/AkiZip/releases/tag/0.4.4
- Source repository cloned locally for context. The README links to Hosted Weblate at https://hosted.weblate.org/engage/akizip/ and identifies a single translation component/resource `akizip`.
- README confirms this is a Linux application, not an Android app.

## Weblate availability

The public engagement page is reachable and currently reports 260 strings across 14 languages, 82.9% overall. This is aggregate project information, not current Swedish statistics.

The authenticated Hosted Weblate API does not expose a project/resource with slug `akizip`: `/api/projects/akizip/`, `/api/components/akizip/akizip/`, and `/api/translations/akizip/akizip/sv/` each return 404. A paginated scan of all 1,940 projects in the current API inventory found no AkiZip entry. The HTML project page `/projects/akizip/` returns 403. Therefore current Swedish statistics, full PO file, and workflow status cannot be fetched, and no translation was edited or uploaded.

The public engagement page does not prove that the component is active or that the screenshot's earlier 0% Swedish status is current. No file was downloaded from Weblate.

## Work done and blocker

- Confirmed the upstream source and latest release.
- Confirmed the advertised Weblate URL and translation resource slug from upstream README.
- Did not perform translation edits or validation because the current Weblate project/component is absent from the API inventory and inaccessible at its project page.
- Blocker: Hosted Weblate project/API availability or project slug/permissions must be corrected upstream before the Swedish source/statistics/workflow preflight can be completed.
