# Hunspell-SV: granskade undantag

Hunspell med den installerade svenska ordlistan (`sv_SE`) rapporterade 18 unika okända former i hela PO-filen. Varje form granskades i sitt sammanhang. Den fullständiga listan finns i [hunspell-unknown.txt](hunspell-unknown.txt), och texten som kontrollerades i [hunspell-input.txt](hunspell-input.txt).

- Projekt- och produktnamn: `AccountsService`, `Endless`, `Foundation`, `Inc.`, `malcontent`.
- Protokoll, identifierare och kommandoradsargument: `UID`, `URI`, `--state-directory`, `--cache-directory`, `-k`, `-l`.
- Förkortningar och klassificeringar: `oars`, `OARS-filter`.
- Giltiga svenska sammansättningar och sökord: `appbegränsningar`, `sessions-`, `Subjekttypen`, `webbfilterlistor`, `webbfilteruppdatering`.

De okända formerna är namn, tekniska värden eller begripliga svenska sammansättningar. Ingen automatisk stavningsändring gjordes och inga ord lades till i systemordlistan.
