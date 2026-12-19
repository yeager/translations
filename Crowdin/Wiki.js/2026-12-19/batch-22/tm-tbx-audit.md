# TM- och TBX-kontroll

- Granskade lokala Swedish TM-data efter motsvarande path-length- och URL-escape-strängar. Inga exakta träffar med tillräcklig kontext användes automatiskt; översättningarna valdes mot releasekällan och nycklarnas användning.
- Granskade tillgängliga F-Droid- och Flathub-TBX-filer. Ingen post för `page path`, `sökväg`, `Wiki.js feedback board` eller de aktuella UI-termerna fanns; därför användes ingen TBX-term som styrande.
- Kör `l10n-lint --terminology` på 46-strängsdeltat och hela JSON-katalogen. Båda rapporterna har noll fel och noll varningar.
