# RepoMaker – svensk översättning

Underlaget bygger på [master dce3a3b](https://gitlab.com/fdroid/repomaker/-/commit/dce3a3b062598b534ca9fec82f64ddf80170fd2a). De tidigare svenska förslagen matchar samtliga 224 Django- och 65 JavaScript-nycklar i revisionens mallar.

Django använder redan globalt stöd för svenska i LANGUAGES. Projektets Weblate-komponenter har new_lang=contact. Tidigare försök att skapa språkfiler nekades med HTTP 403. Ingen publicering har gjorts.

Add-swedish.patch lägger till de två PO-filerna på projektets ordinarie sökvägar. Patchen har tillämpats i en separat klon och filerna har jämförts byte för byte. Den är ett lokalt underlag för eventuell hanterad aktivering.

## Kontroller
- Msgfmt och gettext-uppslag godkändes för alla 289 poster, inklusive sex pluralposter.
- Källmallarnas formatflaggor bevarades. Weblates read-only-flaggor i det äldre underlaget togs bort.
- L10n-lint gav 0 fel och 4 varningar för svenska tidsangivelser.
- Svlang, hunspell-sv, swedish-foss-terminology och 15 svenska översättningsminnen användes som stöd. Gitleaks fann inga träffar.
- Fullständig körning av RepoMaker har inte verifierats.

Kör verify.py för att kontrollera mallnycklar, kompilerade uppslag och pluralformer lokalt.
