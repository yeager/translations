# Vikunja: svensk mobilgranskning, batch 2–4

Datum: 2026-12-07. Tre batcher med sammanlagt 300 strängar från mobilappen granskades mot den senaste fullständiga Crowdin-exporten. Alla 300 var saknade vid granskningen.

## Innehåll och terminologi

- Batch 2: projektflytt, uppgiftsstatus och prioritet, relativa tider, datum, upprepningar, påminnelsevillkor, synkroniseringsfel och första synkroniseringen. `Every second` betyder i det här sammanhanget `Varje sekund`, inte `Varannan sekund`. Numeriska intervall återges med `Med {count} … mellanrum`.
- Batch 3: konton, utloggning, gäst- och sessionsstatus, projektöversikt, sparade filter, favoriter, tema och projektträd. Dialogtexter skiljer mellan lokal borttagning och att flytta en redan synkroniserad uppgift till papperskorgen.
- Batch 4: bakgrundssynkronisering, sessionstillstånd och fel, uppgiftsåtgärder, papperskorg, väntande ändringar och synkroniseringsfel. `task` → uppgift, `project` → projekt, `label` → etikett, `due date` → förfallodatum, `assignee` → tilldelad person, `account` → konto, `attachment` → bilaga och `trash` → papperskorg följer termbanken och Vikunjas produktkontext.
- Systemnamn och protokoll som iOS, Android, CalDAV, HTTP(S) och TLS behålls. `outcome`-träffarna från svlang finns endast i platshållaren `{outcome}`.
- ICU-pluraler, variabelnamn, API-värden och radbrytningar bevaras. Svenska citattecken används för uppgiftsnamn och projektnamn.

## Kontroller och Crowdin

Varje batch hade 0 linterfel och 0 lintervarningar efter granskning. `svlang skrivregler` hittade inga skrivregelfel. Crowdin QA-API förkontrollerade alla tre batcher utan fel. Efter inskickning finns alla 300 förslag exakt i nya fullständiga exporter; Crowdin rapporterar 0 QA-fel i batcherna. Inga översättningar godkändes.

Mobilkomponenten har nu 555 svenska förslag, samtliga 555 passerar Crowdin QA, och 1 980 mobilsträngar återstår. Se batchernas XLIFF, inskickningsloggar, live-verifieringar och QA-rapporter. Den fullständiga katalogen har 0 linterfel och 563 varningar, huvudsakligen från kvarvarande källidentiska engelska strängar och tidigare poster utanför dessa batcher.
