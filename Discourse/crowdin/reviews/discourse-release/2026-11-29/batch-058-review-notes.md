# Batch 058 review — Discourse release (branch 244)

- Fetched 35 current source strings and Swedish translations from Crowdin; all were untranslated. Scope: group membership, email-code login and signup, passkeys, GIF picker, and workflow-editor labels.
- Reviewed and submitted 35 forms. Exact-source matches in `swedish-tm` were reviewed: `Check your email` → `Kontrollera din e-post` and `Resend code` → `Skicka verifieringskoden igen`; the latter wording was also applied consistently to the countdown button.
- `msgfmt --check --check-format`, `l10n-lint --language sv --terminology`, `svlang svengelska`, `svlang skrivregler`, Hunspell, and custom placeholder/HTML/no-triple-letter/no-plugin checks passed. Hunspell flags `Klipy`, a product name, and preserved placeholder tokens. Crowdin QA preflight flagged only the product name `Klipy`; this exception is documented. No accelerator markers occur.
- Uploaded through Crowdin API and verified 35/35 forms by readback. Approval records remained unchanged (3,592 rows across affected files).
