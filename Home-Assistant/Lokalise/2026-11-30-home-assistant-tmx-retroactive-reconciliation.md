# Home Assistant TMX – retroaktiv avstämning

Datum: 2026-11-30

Granskning av den kanoniska Core-minnesfilen visade att 70 enheter med sparad ändringshistorik hade det tidigare svenska segmentet i stället för värdet i historikens `after`. Det gällde korrigeringar från batch 151–155. Samtliga 70 svenska segment har nu uppdaterats till återlästa måltexter och kontrollerats mot ändringshistoriken.

Korrigerade även de fem batchmanifesten så fältet `sv` stämmer med Lokalise-återläsningen för direkta ändringar och med referensmålet efter synkning. Källtext, nyckel-ID, översättnings-ID och motivering bevaras.

Verifiering: `append_verified_home_assistant_tmx.py` kördes mot alla fem manifest; TMX-validering godkändes med 58 686 enheter (57 503 Lokalise-ID, 1 183 äldre källnycklar). En separat genomgång bekräftade att samtliga 70 historikposter med `after` nu matchar svenska TMX-segmentet (0 avvikelser). De fyra riktade verktygstesterna passerar.

Verktygsfel rättat: vid tidigare manifestbygge kunde `sv` bli kvar från den ursprungliga livehämtningen trots att `previous_review.after` dokumenterade den sparade rättelsen. Verktyget stämmer nu av sparad ändringshistorik mot segmentet vid varje skrivning och rapporterar uppdaterat antal poster.
