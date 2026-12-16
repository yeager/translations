# Keycloak Swedish Weblate review — 2026-12-16

## Scope and live result

Reviewed 110 candidate strings row by row, all nine empty-unit queues, and Weblate's flagged checks. The full catalog contains 5,736 units across nine Swedish components; the latest API inventory reports 5,736 translated, zero empty, zero fuzzy, and 10 failing checks.

- The review history records 182 correction entries across 169 distinct unit IDs. API logs show 126 saved writes and 56 strings already correct at read-back; each write was source-guarded and verified.
- Reviewed and corrected 54 client-scope entries to use the project glossary term `klientomfång`. OAuth's literal `scope` parameter remains unchanged where it is a protocol identifier.
- Five additional context errors were corrected (`Discouraged`, locale, and Verifiable Credentials strings). Ten UI help strings had their terminal punctuation aligned with the source, clearing the transient unmatched-endpoint checks. Three final placeholder/boundary refinements were read back as well.
- All nine empty-unit queues are empty. The ten remaining admin-ui checks cover accepted product/technical terms and identifiers: Representation, AuthnContext DeclRefs, X-Robots-Tag, LoA, Kerberos, Google Authenticator, RSA, Policy, the cryptographic-binding help string, and SD-JWT VC.

## Review tools used

- `svlang svengelska`, `svlang skrivregler`, and `svlang check` over the full 5,736-target extraction; writing-rule output is clear. Anglicism and language-analysis findings were screened against UI context.
- Hunspell Swedish `sv_SE`; flagged technical names, protocol identifiers, proper nouns, and valid compounds were manually assessed.
- Swedish FOSS term bank, Keycloak project TBX glossary, and Swedish Weblate TMX exact matches.
- Full-catalog `l10n-lint` and a follow-up lint of all 169 changed unit IDs: 0 errors and 0 warnings. Informational notes for boundary style, length, and consistency still require context judgment. Placeholders, HTML, and source/target meaning were manually checked on edited entries.

Terminology notes: `Pagination` is `sidindelning`; `Credential` uses `autentiseringsuppgift` in authentication UI and `intyg` in OID4VC; the OAuth parameter name `scope` is retained while its concept is `omfång`; Keycloak-specific `Realm` is retained where it denotes that product entity. The user's approved example-domain translation `example.com` → `exempel.se` and the official ETSI identifier exception are handled by the reviewed l10n-lint tool.

Punctuation review: l10n-lint checks terminal punctuation and boundary characters; Weblate also flags unmatched sentence endings. Swedish ellipses, quotation placement, and established abbreviations are handled as documented exceptions. On this pass, ten extra terminal periods in fragments were removed to match their English source; missing punctuation in the source was preserved. The changed-unit linter reports one information-only difference for Swedish typographic quotation marks around the OAuth example value.

## Audit files

- `row-audit.tsv` / `row-audit.json`: row-level decisions and notes (235 records)
- `review-corrections.json`: correction history (182 records across 169 unit IDs)
- `api-write-readback.json`: Weblate API save and read-back history (182 records)
- `component-final-status.json`: latest API counts for every component
- `admin-ui-checks-final.json`: the ten current Weblate check entries
- `qa-*`: full-catalog svlang, Hunspell, and l10n-lint results; changed-unit lint
- `client-scope-term-sweep-write-readback.json`, `targeted-context-fixes-write-readback.json`, `punctuation-check-resolution-write-readback.json`, `placeholder-boundary-fixes-write-readback.json`: focused correction evidence
- `termbank-evidence.csv`, `tm-exact-matches.txt`, `toolchain-summary.txt`: terminology evidence

All edits were saved through the Weblate API while preserving existing translation state. Reviewer approval remains subject to Weblate's permissions and workflow.
