# l10n-lint-flagga, batch 19

`duplicate-words` rapporterar att `UUID` återkommer i källans två pluralformer (`UUID | UUIDs`) och måltexten (`UUID | UUID-värden`). Det är avsiktligt: varje pluralform måste namnge UUID-resultatet. `UUID-värden` ger en idiomatisk svensk plural utan att ändra akronymen.
