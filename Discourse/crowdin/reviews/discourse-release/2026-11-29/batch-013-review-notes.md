# Discourse release, batch 013

- 35 strings reviewed against fresh Crowdin sources and context; 35 Swedish forms prepared.
- Local Swedish Crowdin TMX exact match “Email address” → “E-postadress” was checked and adopted. Existing Discourse branch usage supports “webhook/webhookar”; the translation retains that technical term.
- “Logs & screening” is rendered as “Loggar och spärrlistor” because the page manages staff logs and addresses blocked from registration. Email and invite actions use the project’s existing “e-post” and “inbjudan” terms.
- `msgfmt --check --check-format`, `l10n-lint`, `svlang svengelska`, `svlang skrivregler`, Hunspell sv_SE, placeholder and repeated-letter checks passed. Hunspell flags are technical webhook terms and SMTP, reviewed manually.
- Suggestions will not change approval status.
- Crowdin QA flagged “webhook”, “webhookar” and “SMTP-information”; these are valid project/API terms and a standard Swedish inflection, manually checked.
