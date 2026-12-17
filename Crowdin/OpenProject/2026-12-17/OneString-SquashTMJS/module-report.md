### OpenProject – `/dev/squashtm_integration/config/locales/js-en.yml` (2026-12-17)

- Senaste stabila release: OpenProject v18.0.2 (2026-12-09). Fil 21653 var aktiv utan arbetsflöde.
- Före: 0/1 fras och ord. Efter: 1/1 fras och ord (100 %), QA 0 godkända/1 stavningsflagga.
- 1 ny svensk post: `SquashTM` → `SquashTM`. Det är produktnamnet för integrationens arbetsobjektsflik och behålls enligt officiella produkt- och OpenProject-källor.
- Crowdin API-posten lästes tillbaka direkt och i aktuell språklista; texten matchar exakt. Hela filen innehåller en synlig sträng och servervärdet stämmer med den granskade filen.
- Validering: YAML, `msgfmt`, l10n-lint utan `--gtk` (0 fel/varningar), svlang (10/10; inga skrivregelfel), TBX (1 term/0 missar), samt platshållare, markup, URL:er, acceleratorer, pluraler och radbrytningar passerade. Hunspell/Crowdin markerar produktnamnet `SquashTM`; dokumenterat undantag. TMX-kontroll hittade ingen exakt termträff.
- Projektstatus: 11 103/12 261 → 11 104/12 261; 1 158 → 1 157 saknade; 36 → 35 ofärdiga filer (144 totalt).
- Arkiv: `Crowdin/OpenProject/2026-12-17/OneString-SquashTMJS/`.
