# Keycloak Swedish Weblate review — 2026-12-16

## Scope and result

Reviewed all 110 candidate strings added since the previous saved review, row by row. Also reviewed all nine empty-unit records and the 13 flagged Weblate checks.

- 56 corrections or missing translations were submitted and checked against Weblate; 60 reviewed corrections total including four check-queue corrections.
- 54 candidate rows were checked and retained unchanged.
- A full-catalog tool sweep covered all 5,736 translated units; it found 14 additional clear issues that were corrected through the API and read back. The correction log now records 74 reviewed targets.
- All five shared `Address must contain only ASCII characters.` units were translated and individually read back from Weblate.
- Final inventory: 5,736/5,736 translated across nine Swedish components, zero empty strings, zero fuzzy strings.
- Ten admin-ui Weblate checks remain. These flag accepted Swedish/technical terms and protocol or product identifiers that are intentionally retained: Representation, AuthnContext DeclRefs, X-Robots-Tag, LoA, Kerberos, Google Authenticator, Kerberos realm, RSA, Policy, SD-JWT VC. The account e-mail HTML check and the Favicon/Tokens checks are resolved.

## Review tools used

- `svlang check`, `svlang svengelska`, and `svlang skrivregler` were run over all 5,736 translated units. Their output exposed 14 clear defects that were corrected; remaining diagnostic findings are logged for contextual follow-up.
- Hunspell Swedish (`sv_SE`); flags were manually inspected and technical names/API identifiers were not treated as Swedish misspellings
- Swedish FOSS term bank, exact term lookup
- Keycloak Swedish TBX glossary
- Swedish Weblate TMX exact matches
- Manual check of placeholders, HTML tag counts, API identifiers, and source meaning

`Pagination` follows the term-bank and TM entry `Sidindelning`. `Credential` uses the project glossary and FOSS term bank term `Autentiseringsuppgift`; full-catalog QA caught and corrected mistranslations as `referenser`/`intyg`. The same sweep corrected incomplete GSS Delegation Credential labels, a clipped scope help string, and a missing colon before an error placeholder. Keycloak's `Realm` glossary entry and the Weblate TM were checked before retaining Keycloak-specific `Realm` usage. OID4VP `credential` is translated as `intyg`, while user-identifying `principal` is rendered as `användaridentitet`.

## Audit files

- `row-audit.tsv` / `row-audit.json`: per-row review record for the 110 candidates, check queue, and 14 full-catalog QA findings
- `review-corrections.json`: reviewed targets and reasons
- `api-write-readback.json`: Weblate API write/read-back record
- `component-final-status.json`: current translated/empty/fuzzy/check counts per component
- `*-checks-final.json`: current remaining admin-ui checks
- `qa-*`: svlang, Hunspell, full-catalog l10n-lint, and per-catalog review outputs
- `termbank-evidence.csv`, `tm-exact-matches.txt`, `toolchain-summary.txt`: terminology evidence

All edits were submitted through the Weblate API. Newly entered translations were set to translated state; reviewer approval remains subject to Weblate permissions/workflow.
