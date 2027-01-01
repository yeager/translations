# po4a – teknisk kontroll av svensk dokumentation

Weblates 112 kontrollträffar inventerades. Många gäller oförändrade DocBook- eller kodfragment. Fem poster rättades manuellt. Bland annat återställdes Perls körbara `next PARAGRAPH;`, och platshållaren `MASTER_FILE` bevaras i kommandosyntaxen.

Hela PO-filen importerades till [Weblate](https://hosted.weblate.org/projects/po4a/po4a-doc/sv/). Samtliga fem ändringar återlästes och verifierades. Körbara rader i det berörda Perl-exemplet jämfördes med källan.

Msgfmt, l10n-lint, svlang, hunspell-sv, swedish-tm och swedish-foss-terminology användes. Lint gav 0 fel och en varning om skiljetecken i Perl-kod. Kodens syntax bevarades vid manuell kontroll.
