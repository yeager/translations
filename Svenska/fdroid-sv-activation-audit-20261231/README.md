# F-Droid Swedish activation audit

The upstream master configuration still omits `sv` from `languages`. The open draft merge request !1688 adds it. The production CI uses the main language list. The separate `gitlab_ci_languages` list controls the GitLab Pages test build.

The upstream `tools/print-language-status.py` requires more than 99% translation for f-droid, website and website-pages before suggesting launch. The live Weblate API reports 100% for Swedish in f-droid and website. Swedish website-pages returns 404, so the launch criterion is not met. Website docs and posts also return 404. See the accompanying API snapshot.

All three website catalogs were prepared locally and generated successfully with po4a. The combined local Jekyll build succeeded with Swedish enabled in the test configuration. Shared-destination warnings remain and the build is not proof of live deployment.

The Weblate components use URL-based new-language requests. The existing draft MR should remain pending until the maintainers establish the Swedish translations in the official workflow and confirm the launch criterion. The MR description predates the local build and should be updated by its author when GitLab access is available.

- Activation request https://gitlab.com/fdroid/fdroid-website/-/merge_requests/1688
- Upstream launch check https://gitlab.com/fdroid/fdroid-website/-/blob/master/tools/print-language-status.py

## Förnyat API-försök

Weblates dokumenterade POST-endpoint för nya översättningar svarade HTTP 403 (permission_denied) för website-pages, website-posts och website-docs. Svaret anger att kontot saknar behörighet att lägga till översättningsfilen. Se fdroid-swedish-creation-attempt-20261231.json. Kategoriernas svenska texter har däremot kompletterats via helfilsuppladdning.
