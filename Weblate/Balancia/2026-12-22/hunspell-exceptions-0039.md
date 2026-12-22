# Hunspell exceptions — batch 0039

Reviewed flags that are not Swedish spelling errors:

- Service/company names and identifiers: AWS, Backblaze, Infomaniak, kDrive, Cloudflare R2, Swiss Backup and MinIO.
- Product/security terms that must retain their exact spelling: `age-keygen` and the `age1` public-key prefix.
- `Balancia Backups` is the exact cloud folder name shown to users. `{account}`, `{provider}` and `{schedule}` are runtime interpolation keys and must remain exact.
- Capitalization/word-form splits such as `R2` and `Swiss` come from provider names, not Swedish prose.

No ordinary Swedish misspellings remain in the batch.
