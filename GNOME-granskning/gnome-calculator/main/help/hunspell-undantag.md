# Hunspell-undantag — GNOME Calculator Hjälp

`hunspell -d sv_SE -l` kördes på granskningens måltexter. Alla signaler granskades i sammanhang; listan innehåller inga oåtgärdade stavfel.

- Matematiska funktionsnamn och operationer: `abs`, `ceil`, `cis`, `floor`, `int`, `ln`, `modexp`, `sgn`, `NXOR`, `XNOR`. Dessa är namn på operationer, inte löptext.
- Matematik- och talformatstermer: `Avogadros`, `exponentiering`, `exponentlägestal`, `indexlägestal`, `talbaskonvertering`, `talformat`, `talläge`, `tvåkomplementet`, `standardordstorleken`, `Historikvyn`, `Talläget`, `avskrivningsbara`, `inversfunktioner`, `inverssymbolen`, `takfunktionen`. De är egennamn, tekniska ord eller regelbundna svenska sammansättningar.
- Källnära exempel eller tekniska symboler: `6B`, `Escape`, `1A₁₆`, `1010₂`; dessa står som oförändrade värden eller tangentnamn.
- Hunspell markerade även ord intill skiljetecken och ett avstavat `längd-`; stavningen kontrollerades mot den fullständiga målsträngen.
