# CjBlog — svensk radgranskning

Granskad 2026-12-10 via Transifex API. Alla tre aktuella resurser är fullständigt granskade: **847 av 847 rader**, 0 tomma mål och 0 rader utan granskningskvitto. Fördelning: Administration Language 469, Administration Menu Language 48 och Front-end Language 330. Färsk API-avstämning visar 0 målskillnader utanför sparade radkvitton; samtliga granskade mål lästes tillbaka.

Front-end Language-batch 011 granskade de sista 59 tidigare okvitterade raderna. 48 mål fylldes i eller korrigerades; alla 59 lästes tillbaka. Bland korrigeringarna finns `Het` → `Populär`, `Frågesport` → `Frågesporter`, saknad svensk meningspunkt och CjForum-termen `Ta bort permanent`. Källans felaktiga dubblering av “like” i `COM_CJBLOG_POINTS_DISLIKED_ARTICLE` översattes enligt nyckelns innebörd; källan upprepar “with us” i `COM_CJBLOG_GDPR_TITLE`, vilket inte upprepas på svenska.

QA för sista batchen: `msgfmt --check` passerade; `l10n-lint` 0 fel/0 varningar; `svlang` 0 skrivregelfel och 0 anglicismer; Hunspell 0 okända ord. Platshållare och HTML-taggar verifierades radvis. TM och termbank konsulterades.

Transifex-teamrollen är översättare, därför går det inte att ändra serverns reviewer-flaggor. Alla 847 radbeslut dokumenteras i granskningskvitton, den kompletta PO-filen och `sv-transifex-cjblog.tmx`.
