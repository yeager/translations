# F-Droid-webbplatsen – svensk leveranskontroll

Källrevisionen är 5cc8983551e091e5770270d0f1f92905c325dfef. De lokala katalogerna jämfördes med källtexter som extraherats från denna revision.

Dokumentationskatalogen anpassades till den aktuella extraktionen. Tolv nya kodfragment bevarades ordagrant och tre gamla nycklar togs bort. Sidor och nyhetsinlägg har redan samma nycklar som extraktionen. alignment.json redovisar ändringen.

Alla tre PO-filer passerade msgfmt. L10n-lint rapporterade 0 fel och 147 varningar för dokumentationsfilen. Svlang, Hunspell, svenska TMX-minnen och FOSS-termbanken kördes på dokumentationsunderlaget. Kodfragment är olämpliga för vanlig stavningsgranskning.

Weblate saknar svenska för Website Pages, Docs och Posts. Tidigare försök att skapa språken nekades med HTTP 403. Inga nya språk skapades eller laddades upp i denna kontroll.

[MR 1688](https://gitlab.com/fdroid/fdroid-website/-/merge_requests/1688) är fortfarande ett öppet utkast som lägger till sv i _config.yml. Dess ändring är sammanfogningsbar enligt GitLab. Webbplatsens publicering av svenska är ännu inte verifierad.
