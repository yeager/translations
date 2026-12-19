# Keycloak Swedish Weblate review — 2026-12-19

The full Swedish catalog was reviewed row by row on December 16 (5,736 units at that snapshot). I refreshed it through the Weblate API on December 19: the current catalog has 5,730 units, all translated, with no empty or fuzzy translations. Six upstream-removed source units were excluded; no new units were added.

The source refresh changed four existing targets across the catalog, including the same `Verifiable Credential Offer` string in two components. Those two use the accurate singular translation `Erbjudande om verifierbart intyg`. I refined two refreshed Admin UI help texts for Swedish syntax, precise boolean wording, and completeness. Both were saved through the Weblate API and verified by read-back. The full row-by-row review and tool evidence from December 16 were reused without repeating unchanged rows.

The 10 remaining Admin UI checks cover reviewed protocol identifiers, product names, cryptographic terms, and other accepted technical wording. They were checked against context and remain unchanged. I also revised one unreviewed Base E-mail template body that was absent from the previous audit: `executeActionsBody`. The updated Swedish was saved via API and verified by exact read-back; it remains translated and awaits reviewer approval. Overall, all nine components are still 100% translated; no untranslated or fuzzy units remain.

Quality checks on the two refreshed Admin UI strings and the added email-template review: `msgfmt --check` passes; `l10n-lint --terminology` reports no issues; `svlang` reports no anglicisms or writing-rule errors. Hunspell flags only `Identity`, `Brokering`, and `JWT-auktoriseringsbidraget`, retained as an API name/acronym and a technically correct compound. Placeholders and terminal punctuation match the source.

See `status.json`, `live-admin-ui-checks.json`, `changed-units-2026-12-19.po`, `review-write-readback.json`, and `qa-summary.json` for the live status, the current ten checks, resulting translations, verified writes, and focused QA.
