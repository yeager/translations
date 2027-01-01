# F-Droid – kontroll av villkor för svensk lansering

F-Droids tools/print-language-status.py väljer språk som har över 99 % översatt i komponenterna f-droid, website och website-pages och som ännu saknas i webbplatsens languages-lista.

Vid kontrollen innehöll [Android-klientens svenska resurser](https://gitlab.com/fdroid/fdroidclient/-/tree/811ce654316b604af83277c6ee3e6cae06c70eb5/app/src/main/res/values-sv) samtliga 492 namn som var översättningsbara i standardfilen strings.xml. Ingen skillnad i printf-platshållare hittades. Femton värden var identiska med engelskan, bland annat produktnamn och internationella beteckningar.

Audit.py hämtar samma filer vid aktuell master och sparar revision och jämförelser i audit.json. Kontrollen gäller dessa Android-resursfiler. Den verifierar inte den aktuella Weblate-statistiken, alla översättningars betydelse eller publicering på f-droid.org.

Webbplatsens svenska kandidater och lokalt byggtest finns i [fdroid-build-verified-20270101](../fdroid-build-verified-20270101/). Den officiella språklistan saknade svenska vid kontrollen. Den öppna MR 1688 var fortfarande ett utkast.
