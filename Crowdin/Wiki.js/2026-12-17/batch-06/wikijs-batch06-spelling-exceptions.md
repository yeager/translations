# Stavningsundantag – Wiki.js batch 6

`hunspell -d sv_SE -l` och Crowdin-QA flaggar bara etablerade facktermer, produkt-/API-namn, tekniska värden och sammansättningar. De har granskats och behålls:

- Cron: `cron-schema`, `crontab-uttryck`, `Crontab-generator`, `Stegintervall`.
- Web Crypto API: `Web`, `Crypto` (namnet på API:t; bevaras exakt).
- Protokoll, standarder och tekniska värden: `HTTP`, `HTTPS`, `Web Crypto API`, `ISO 8601`, `RFC 2822`, `UTC`, `Unix`, `mailto:`.
- Giltiga svenska sammansättningar som stavningskontrollen inte känner igen: `Unix-tidsstämpel`, `tidszonsförskjutning`, `Datum- och tidskonverterare`, `Månadsvis`.
- Intakta platshållare som stavningskontrollen delar upp i engelska ord: `{algorithms}`, `{features}`, `{count}`, `{format}`, `{message}`, `{year}`, `{from}`, `{to}`, `{n}`, `{zone}`.

Crowdins egen QA-validering före uppladdning gav 8 stavningsflaggor för de här termerna och inga skiljeteckens-, nummer-, platshållar- eller andra fel. Numeralen `1` i den månatliga förinställningen behålls som `Dag 1 varje månad`.
