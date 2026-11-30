# Insert Video – granskning 2026-11-29

- 10 källposter granskades radvis. De två identiska källsträngarna “Insert Video” granskades separat och delar samma svenska översättning.
- `msgfmt --check --check-format`: godkänd efter att den identiska källsträngen deduplicerades enbart i gransknings-PO:t. `l10n-lint` med terminologi, `svlang skrivregler`, `svlang svengelska` och Crowdin preflight QA passerar utan fynd.
- Alla 10 Crowdin-översättningar återlästes exakt. QA 10/10 passerade, 100 % översatt och 0 % godkänt; tidigare godkännanden oförändrade.
- Källans parenteser kring valfria fält bevarades. Kommatecken, kolon och ordningsföljd i formatet `URL,etikett,språkkod` är oförändrade. Knapparna är korta svenska verb; ellipsen i platshållaren följer svensk skrivregel.
