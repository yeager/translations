# Hunspell exceptions — batch 0040

Reviewed flags that are not Swedish spelling errors:

- Provider names and standards: AWS, Backblaze, Infomaniak, kDrive, Cloudflare R2, MinIO, Swiss Backup and WebDAV. `bucket` is retained as the S3 storage term in the field label.
- Runtime interpolation keys and ICU branch names such as `{count}`, `{total}`, `{size}`, `{when}`, `{groups}`, `{schedule}`, `one` and `other` are technical and remain exact.
- `Balancia`, `Balancias` and `Balancia.` are product name/inflection or punctuation forms. `Appnyckel` is the established user-facing OAuth app key label; `återanropsadress` is the Swedish equivalent of callback address.
- Capitalization/word-form splits such as `R2`, `S3` and `Swiss` come from provider names, not Swedish prose.

No ordinary Swedish misspellings remain in the batch.
