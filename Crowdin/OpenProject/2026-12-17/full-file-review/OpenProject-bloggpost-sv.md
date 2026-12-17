# Svenskan i OpenProject är komplett i Crowdin

De saknade svenska strängarna i OpenProjects utvecklingsfil är nu översatta. Jag gick igenom 1 099 strängar i elva omgångar och granskade också äldre översättningar där jag hittade tydliga språkfel. Arbetet omfattade bland annat inställningar, aviseringar, projekt, API-beskrivningar och hjälptexter.

Jag använde källtext och sammanhang för att välja formuleringar och bevarade tekniska värden, länkar, platshållare och formatering. En fullständig kontroll med formatverktyg, l10n-lint, svensk stavningskontroll och OpenProjects terminologilista hittade inga fel i filstrukturen eller platshållarna. Jag sparade underlag och verifierade varje inskickad översättning genom att läsa tillbaka den från Crowdin API.

Crowdin visar nu 6 038 av 6 038 strängar översatta. Godkännandegraden är däremot 18 procent, så de nya texterna väntar fortfarande på granskning och godkännande. Ändringarna gäller utvecklingsfilen `/dev/en.yml`; det betyder inte att den svenska översättningen redan ingår i en OpenProject-release.

När jag kontrollerade den senaste versionen var OpenProject 18.0.2, publicerad den 9 december 2026. [Versionsanteckningarna för 18.0.2](https://www.openproject.org/docs/release-notes/18-0-2/) beskriver den aktuella releasen.
