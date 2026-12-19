# Gitea Swedish localization review

- Checked: 2026-12-19
- Latest release: Gitea 28.5.0, released 2026-12-17.
- Crowdin component/file: `gitea` / `options/locale/locale_en-US.json` (file ID 76).
- Swedish status before: 99% translated, 26% approved, 187 unfinished words.
- Swedish status after: 100% translated, 26% approved, 0 unfinished words.
- Changes: 18 new translations; 0 corrections to existing translations.
- Upload: added through the Crowdin editor because API authentication was unavailable in the session. Crowdin confirmed “Successfully added 18 translations”; the untranslated filter then showed no strings, and the overview showed 100% translated / 0 unfinished words.
- Review: used Gitea SSH key management, repository migration/mirror, blame, and merge-hook contexts. Preserved placeholders `%[1]s` and `%[2]s` in the merge-hook message.
- Validation: source and reviewed JSON snapshots are valid JSON. The placeholder formats `%[1]s` and `%[2]s` are unchanged. No plural forms, markup, or accelerator markers occur in the reviewed entries.
- Approval: 26%; review/approval remains with Crowdin maintainers.
- Limitation: Crowdin full-catalog export returned an HTML login response, so this was a review of all 18 currently untranslated strings, not a line-by-line review of the entire existing Swedish catalog. No full catalog export was attempted again today.

Release references: https://github.com/go-gitea/gitea/releases and https://blog.gitea.com/release-of-28.5.0/
