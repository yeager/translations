# 0 A.D. Swedish review notes: rows 4701–4900

All rows were inspected against a fresh Transifex API snapshot. The final target forms below were read back from the API.

## Rows 4701–4800

- **4713 — Skirmisher Harassment:** `Skärmytslarnas anfall`; uses the attested Swedish military term *skärmytslare*.
- **4716 — triple charge:** `tredubbla anfall`; preserves the attack meaning in concise Swedish.
- **4744 — Bindusara description:** restored the complete description and paragraph break: `Bindusara sägs ha erövrat områden söder om riket.\nSoldater: +15 % erövringsstyrka.`
- **4768 — Marian Legionaries and Centurions:** `Legionärer och centurioner från Marius armé: +10 % förflyttningshastighet.` The old adjective could be mistaken for a reference to Mary; the source refers to Gaius Marius.
- **4773 — Sacrificial Rites:** `Offerriter`; correct Swedish compound (not `Offersriter`).
- **4786 — Siege Rams, Elephants, and Champion Infantry +25% Health:** `Murbräckor, elefanter och mästarinfanteri: +25 % hälsa.`

## Rows 4801–4900

- **4806:** clarified resistance as `mot kross-, hugg- och stickskador`, matching the game's damage categories.
- **4829:** retained the source's unit in `−20 m i synradie`.
- **4835:** `−20 % erfarenhetskrav för befordran` states that the promotion threshold is reduced.
- **4842:** aligned `Champions` and `capture attack strength` with `Mästartrupper` and `erövringsstyrka`.
- **4848, 4883:** standardized the three damage categories as `kross-, hugg- och stickskador`.
- **4863:** `−50 i trä- och metallkostnad` makes clear both resource costs are reduced.
- **4869:** clarified that the capture-point recovery rate is reduced while enemy civic centers are garrisoned.
- **4870 — Taxiarchēs:** `Taxiark`, the attested Swedish historical term for the Greek military title ([Nordisk familjebok](https://runeberg.org/nfch/0298.html)).
- **4871:** standardized capture strength to `erövringsstyrka` and attack wording to `skada vid närstridsanfall`.
- **4878 — Buddhism:** `Buddism`, the spelling preferred by SAOL.
- **4899:** `Fiendens infanteri` is more idiomatic than the compound `Fiendeinfanteri`.

QA: `l10n-lint` found 0 errors and 0 warnings in each batch; `svlang` writing rules (including punctuation) and anglicism checks found no issues. Hunspell's remaining flags are proper names, format tokens, or punctuation-attached tokens. API `reviewed_flag` is false on the 18 edited rows because the available token cannot set reviewer status; the strings themselves were saved and read back.
