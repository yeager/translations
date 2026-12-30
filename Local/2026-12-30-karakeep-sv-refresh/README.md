# Karakeep – svensk uppdatering

Källrevisionen på main är 641b3e59cb7679ccd3987b29d51b3e2f57db12ee. inputs/ innehåller engelska och svenska kataloger från denna revision och föregående revision. build.py gör en trevägsjämförelse med prior/. Vid överlappande ändringar behålls upstreamtexten förutom uttryckliga rättelser i reviewed.

Förslaget innehåller 1 573 webbsträngar och 885 mobilsträngar. Det skiljer sig från upstream på 106 ställen. conflicts.tsv innehåller 135 överlappande ändringar för fortsatt bedömning. En ny text om bilddelning har lagts till. Tre ytterligare språk- och skiljeteckensrättelser finns i build.py.

review.patch applicerades på en ren kopia av de aktuella svenska filerna och jämfördes med proposed/. qa.py kontrollerade alla 2 458 nycklar och formatmarkörer. Msgfmt och l10n-lint passerade. Projektets i18next-version renderade samtliga strängar utan kvarvarande interpolationsfält. Svlang, Hunspell, svenska TMX-minnen och FOSS-termbanken användes som stöd.

Fullständig UI-körning och oberoende manuell språkgranskning återstår. Karakeeps bidragsregler kräver personlig granskning och samordning med underhållarna. Ingen extern kontakt eller PR gjordes.
