# Nextcloud Password Policy – svensk radgranskning

- Resurs: `o:nextcloud:p:nextcloud:r:password_policy`.
- 32/32 rader har individuella granskningsbeslut; 16 befintliga översättningar rättades och lästes tillbaka från Transifex API.
- Terminologin för `policy` enhetliggjordes till svenska `regler`/`regeluppsättning`. Övriga förbättringar omfattar återanvändning av lösenord, teckenkrav, hashhistorik, giltighetstid och förklaringen av haveibeenpwned.com-kontrollen.
- Färsk API-avstämning: 0 tomma mål och 0 ID-, käll- eller målskillnader. Alla 32 former är insynkade i kanonisk Nextcloud-TMX; 0 TMX-saknade eller avvikande former.
- `msgfmt --check --check-format`, `l10n-lint`, svlang `check`, `skrivregler`, `svengelska`, Hunspell-sv och platshållarkontroll körda. `msgfmt` passerade; svlang gav 10,0 i naturlighet och 0 skrivregler/anglicismer; platshållare matchar.
- `l10n-lint` gav 4 varningar/info: idiomatisk meningsavslutning i läsbara instruktioner samt talet 1 000 000 grupperat med svenskt mellanslag i stället för engelsk kommaavgränsare. Hunspell flaggade endast domännamnet haveibeenpwned.com och egennamnet Nextcloud i en sammansättning.
- Reviewerflaggor ändrades inte eftersom kontot saknar den behörigheten.
- Full avstämning: `final-reconciliation.json`.
