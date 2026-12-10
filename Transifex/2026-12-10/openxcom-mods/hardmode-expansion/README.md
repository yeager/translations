# OpenXcom Mods: Hardmode Expansion

- Resurs: `o:openxcom:p:openxcom-mods:r:hardmode-expansion`.
- Granskade och kompletterade: 25 strängar, raderna 1–25 i den aktuella listan med tomma svenska mål.
- Transifex API: HTTP 200; samtliga 25 värden lästes tillbaka exakt. Resursen har nu 590/1 685 översatta strängar och 1 095 tomma mål kvar. Granskarflaggor ändrades inte.
- Källkontroll: den engelska upstream-filen `source-en-US.yml` hämtades från [hellrazor4223/hardmode-expansion](https://github.com/hellrazor4223/hardmode-expansion/blob/master/Language/en-US.yml), och de 25 källtexterna matchar dess värden.
- Källfel rapporterat: nio kategoriers engelska textvärden ligger på fel `STR_`-nycklar i rad 5–13. Semantiken jämfördes med [OpenXcoms grundkatalog](https://github.com/OpenXcom/OpenXcom/blob/master/bin/standard/xcom1/Language/en-US.yml). Översättningarna för dessa nycklar följer grundkatalogens betydelse. [Issue #4](https://github.com/hellrazor4223/hardmode-expansion/issues/4).
- Kontroller: `l10n-lint` 0 fel/0 varningar; `svlang skrivregler` och `svlang svengelska` utan träffar; `msgfmt --check` godkänd. Hunspell markerade endast egennamn, tekniska tokens och `X-COM-farkoster`; inga ord lades till automatiskt. Alla platshållare bevarade.
- Exakta källträffar i Swedish TM: 0 av 25.

Nästa batch fortsätter från den återstående tomma listan; dessa 25 ID:n är arkiverade och ska inte granskas igen.
