# Calamares: svensk radgranskning

Projektet har en aktuell upstream-release inom 24 månader: Calamares 3.4.3, september 2026. Huvudresursen innehåller 882 svenska strängar. Den här första batchen omfattar de första 50; samtliga radgranskades i käll- och UI-kontext.

Två måltexter korrigerades med stöd av Swedish FOSS Terminology: `Copyright` → `Upphovsrätt` och `Boot Partition` → `Uppstartspartition`. Båda skickades via Transifex API och lästes tillbaka. Övriga 48 måltexter behölls.

QA: l10n-lint 0 fel/0 varningar; svlang naturlighet 10/10, 0 anglicismer och 0 skrivregelfel. Hunspell-SV flaggar produktnamn, etablerade tekniska beteckningar och sammansättningar; inga tveksamma former lades till i ordlistan. API-kontrollen bekräftar att alla 50 aktuella måltexter matchar granskningsunderlaget.

Transifex-teamrollen är översättare, så reviewer-flaggan kan inte sättas. API-ändringarna är sparade men visas fortsatt som ogranskade där.
