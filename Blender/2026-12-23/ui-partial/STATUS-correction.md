# Blender UI – korrigerade uppladdningsfiler

Tre lokala deltafiler med 999, 999 och 318 ändrade poster. Tidigare arkiverade versioner ersätts efter upptäckta felkopplingar mellan källa och översättning samt rättelser av Action- och slot-terminologi. De tidigare filerna ska inte användas för en ny uppladdning.

Utgångspunkt är den tidigare hämtade hela svenska PO-filen. Serverstatus har inte verifierats efter användarens eventuella uppladdning. Kontrollera aktuell serverfil innan import för att undvika att skriva över senare ändringar.

Kontroller: msgfmt --check för hela filen och deltafilerna, l10n-lint utan GTK, strukturell jämförelse av platshållare och radbrytningar samt hunspell sv_SE. Linter rapporterar inga fel. Varningar om procentavstånd avser bokstavliga språkstatistikvärden där båda skrivsätten godtas. Stavningsavvikelser omfattar bland annat Blender-termer, kodidentifierare och engelska tekniska namn. Fullständiga stavningslistor bifogas. TBX-resultaten från föregående granskning behöver läsas tillsammans med rättelserna.
