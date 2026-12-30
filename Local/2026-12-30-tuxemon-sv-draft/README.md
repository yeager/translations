# Tuxemon – svensk lokalisering

Källrevisionen anges i revision.txt. Katalogen base.sv.po innehåller 5 400 unika nycklar, varav 4 761 har svenska förslag. Övriga är tomma. review.tsv visar källtext och förslag för föremål, typbär, konstverk, mat, analysverktyg, teknikhandböcker, moduler, transformationsföremål, gränssnitt, statusnamn, stridstexter och tekniknamn, ortnamn, menytexter, flerspelartexter, varelsebeskrivningar och kategorier, NPC-namn, skyltar och dialoger.

Källfilen innehåller tre dubblerade nycklar. Två har motstridiga engelska värden. source-collisions.json dokumenterar dem. I utkastet finns varje nyckel en gång och de motstridiga fallen är oöversatta. Källprojektet behöver reda ut de motstridiga nycklarna.

msgfmt passerade för den genererade katalogen. l10n-lint passerade för de 4 761 översatta posterna. Svlang, Hunspell, FOSS-terminologibanken och svenska TMX-minnen användes som stöd. Automatisk kontroll ersätter inte granskning i spelet.

Hosted Weblate svarade med HTTP 429 vid kontrollen. Ingen uppladdning eller PR gjordes. Katalogen är ett pågående lokalt utkast.

check-placeholders.py kontrollerar dynamiska fält och radbrytningar i de översatta posterna.

Vissa källnycklar, däribland tvetydiga dubbletter, saknar fortfarande förslag.

Några tekniknycklar är fortfarande oöversatta. Källans tvetydiga nycklar är dokumenterade separat.

Senaste omgången omfattar 4 761 förslag. Platshållarkontrollen och l10n-lint gav inga fel eller varningar. Svlang och Hunspell flaggar bland annat egennamn och läten. De längre dialogerna behöver även kontrolleras i spelet.

Den senaste omgången omfattar även mineralplaketter, forskningsanteckningar, dojon och Greenwash. Några tvetydiga eller ej färdiggranskade poster har lämnats tomma.
