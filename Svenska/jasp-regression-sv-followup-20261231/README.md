# JASP Regression – svenskt översättningsunderlag

Den aktuella [Weblate-katalogen](https://hosted.weblate.org/projects/jasp/jaspregression-r/sv/) innehöll 408 poster och 0 översättningar vid avläsningen. Samtliga källtexter stämde med R-jaspRegression.pot från master. Se live-readback.json.

sv-live-candidate.po är ett svenskt utkast för de 408 aktuella posterna. translations.tsv innehåller textunderlaget. source.patch är diffen för källkods-PR 578 vid revision c8222935821e01c83ac9ae1b673496eafbb0916d. Från dess nya gettext-anrop identifierades 29 texter som saknas i den aktuella katalogen. De finns separat i new-keys.json och new-translations.tsv. sv-candidate.po innehåller både basen och tilläggen. Den behåller äldre nycklar tills projektets ordinarie extraktion avgör vilka som ska utgå.

build.py bygger utkasten. verify.py kontrollerar täckning och HTML-markeringar. Msgfmt och formatkontroller passerade. L10n-lint rapporterade 0 fel och 44 varningar, främst skiljetecken och interpunktion. Svlang, Hunspell, svensk FOSS-termbank och 15 svenska översättningsminnen användes som stöd. Träffar i dessa verktyg är förslag och behöver bedömas i sammanhanget. Gitleaks fann inga läckor.

Weblate rapporterade komponenten som låst vid avläsningen. Inga ändringar skickades till Weblate och låset ändrades inte. Projektets ordinarie veckokörning genererar katalogerna och Weblate hanterar översättnings-PR:er. De 29 tilläggen kan bedömas mot den nya katalogen när källkods-PR:n har införlivats och extraherats. Fullständig R- och JASP-körning för detta språkunderlag har inte genomförts.

## Kontextkontroll av ovanlig pluralpost

Källkoden använder ngettext för att välja mellan ”Regression Plot” och
”Partial Regression Plot” utifrån antalet prediktorer. Det förklarar varför
denna katalogpost har två olika diagramnamn i pluralfälten. Den svenska
kandidaten behåller båda formerna. Den kontrollerade revisionen och kodraden
finns i plural-context.json.
