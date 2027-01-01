# JASP Equivalence T-Tests – svenska rättelser

R-koden vid revision 9c9e140859172143f33aec672821cdabb4977732 använder Equivalence Mass Table som tabellrubrik för prior- och posterior-massa. Tre fotnoter betecknar intervallet med I. De fyra svenska texterna förtydligades med dessa sammanhang som stöd.

Hela den svenska R-filen laddades upp via Weblates API. Jobbet accepterade fyra av 56 poster. Alla fyra verifierades genom ny nedladdning. QML-katalogen undersöktes men ändrades inte.

Weblates R-katalog saknar sex poster jämfört med det lokala förslaget, inklusive tre kompletterande litteraler. De lades inte till genom denna uppladdning. Källsynkronisering återstår.

Msgfmt, l10n-lint, svlang, skrivregler, svengelska, hunspell-sv, svenska översättningsminnen och FOSS-termbanken kördes för rättningarna. L10n-lint gav 0 fel och 0 varningar. Svlangs naturlighetskontroll gav träffar som behöver bedömas i sammanhang. Formatmarkörerna bevarades. Fullständig körning i JASP har inte verifierats för dessa ändringar.
