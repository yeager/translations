# F-Droid Swedish activation check

At the checked master revision, Swedish is absent from the website language list. MR 1688 is open, still a draft, and reports no merge conflicts. Production URLs /sv/ and /sv/packages/ returned English HTML.

Weblate contains complete Swedish translations for the f-droid and website components. Swedish is missing from website-pages. The documented API creation request returned HTTP 403 permission_denied. The response is in website-pages-create.json. No language was created.

The local docs, pages and posts candidates exactly match the three current source templates, with 2,039, 270 and 4,890 entries respectively. All three passed msgfmt. L10n-lint reported 0 errors and 147, 0 and 858 warnings respectively. The other language tools were run on the combined text, with terminology and translation-memory checks. These automated results do not prove every post has been semantically reviewed.

The existing upload timer was waiting. Its last service invocation exited with status 75. GitLab authentication was unavailable through the local Git credential helper. No merge or deployment was performed.

Source templates are identified by their SHA-256 hashes and pinned master revision in candidate-sync.json. The downloaded templates were omitted from this archive. Derived QA text redacts one public APK signing fingerprint that triggered Gitleaks. Original source and candidate files remain in their respective projects.
