import json
from pathlib import Path
D=Path(__file__).parent
p=D/'live.json'; rows=json.loads(p.read_text()); blank=[x for x in rows if not x['api_target'].strip()]
sv=[
'<p>Lokala gränssnitt är inte tillgängliga eftersom ingen drivrutin för paketinsamling är installerad.</p><p>Du kan åtgärda detta genom att installera <a href="https://npcap.com/">Npcap</a>.</p>',
'Ta bort de markerade färgreglerna.','Flytta upp de markerade färgreglerna.','Flytta ned de markerade färgreglerna.',
'Ersätt kolumnerna med standardkolumnerna. Ändringen tillämpas när du klickar på OK eller Verkställ. Avbryt behåller de aktuella kolumnerna.',
'Ta bort de markerade dissektionsbeteendena.','Det här filtret är ärvt från en överordnad profil. Ta bort det där.',
'Kopiera infångningsfilter från en annan profil.','Ta bort de markerade filtren.','Flytta upp de markerade filtren.','Flytta ned de markerade filtren.','Rensa alla filter.',
'Kopiera visningsfilter från en annan profil.','Kopiera makron för visningsfilter från en annan profil.','Skapa ett nytt makro.','Ta bort de markerade makrona.','Kopiera det här makrot.','Flytta upp de markerade makrona.','Flytta ned de markerade makrona.','Rensa alla makron.',
'Det här filtret är ärvt från en överordnad profil. Ta bort det där.','Kunde inte läsa ”%1”.','Det går inte att spara filtren i ”%1”: %2.',
'Paketdetaljer understryker länkar och visar poster för inaktiverade färgregler i kursiv stil. Med ett kursivt typsnitt är det bara färgerna som skiljer dem åt.',
'Dölj oanvända','Dölj omarkerade poster och ärvda poster som åsidosätts av den här profilen.','Dölj de ärvda poster som åsidosätts av den här profilen.',
'Inkludera överordnad profil','Inkludera poster från överordnade profiler','Från %1',' + från %1','Öppna ',
'Används inte: den här profilen innehåller en motsvarande post som åsidosätter den ärvda posten från ”%1”.',
'Använd även posterna från %1.\nEn post i den här profilen åsidosätter en motsvarande ärvd post.','Inkluderad från profilen ”%1”.',
'Lägg till','Ta bort','Kopiera','Flytta uppåt','Flytta nedåt','Töm','Lägg till en ny post.','Ta bort de markerade posterna.','Duplicera de markerade posterna.','Flytta upp de markerade posterna.','Flytta ned de markerade posterna.','Töm alla poster.','Välj först en post.',
'Ärvda poster är skrivskyddade. Ändra dem i den överordnade profilen eller kopiera dem till den här profilen först.','Ärvda poster kan inte flyttas. De placeras alltid efter den här profilens poster.','Välj en enda post att duplicera.','Markera poster som ligger intill varandra för att flytta dem.','Den här profilen har inga egna poster att tömma.','Posterna i den här profilen är dolda.','Dolda poster behålls.','Ärvda poster behålls.',
'%1 har osparade ändringar, så det pausade skriptet kanske inte stämmer med redigeraren. Spara filen och läs in Lua-insticksmodulerna igen (Ctrl+Shift+L) för att tillämpa ändringarna.',
'%1 sparades efter att Lua-insticksmodulerna senast lästes in, så skriptet som körs är inaktuellt. Läs in Lua-insticksmodulerna igen (Ctrl+Shift+L) för att tillämpa ändringarna.',
'Det går inte att redigera filen medan felsökaren är pausad i den. Återuppta körningen för att redigera.',
'%Ln personliga profiler (inklusive underprofiler)…','Sök efter profiler…',
'<html><head/><body><p>Ta bort den här profilen. Systemprofiler kan inte tas bort. Standardprofilen nollställs i stället.</p></body></html>',
'Duplicera den här profilen.','%Ln personliga profiler…','%Ln personliga profiler valda','%Ln personliga profiler (inklusive underprofiler)…','Ny underprofil',
'Duplicera','Nollställ','Ta bort','Återställ','Importera','Exportera','Visa i Finder','Visa i mapp','%Ln profiler exporterade (%1 hoppades över)','Det gick inte att exportera profiler: %1','Det gick inte att exportera profiler.',
'Det går inte att exportera de markerade profilerna. Standardprofilen, globala profiler och borttagna eller ännu inte verkställda profiler exporteras inte.','%Ln profiler importerade (%1 hoppades över)','Flyttad från: %1',
'Flera profiler med namnet ”%1” kan inte exporteras samtidigt. Exportera dem separat.','Ett profilnamn får inte innehålla tecknet ”/”. Använd Ny underprofil för att skapa en profil inuti en annan profil.','En profil får inte heta ”.” eller ”..”.',
'Den här färgregeln är ärvd från profilen ”%1”. Ändra den där.','Standardprofilen har ingen överordnad profil.','Simmande haj','Rör om i vattnet och se vad som dyker upp…','Dölj hajen tills vidare','Visa inte hajen igen.',
'Flytta upp de markerade taggningsreglerna.','Flytta ned de markerade taggningsreglerna.','Ta bort de markerade taggningsreglerna.','ControlBorder',
'border.separator, justerad efter avdelarens kontrastförhållande till CardBackground','border.separator, justerad efter avdelarens kontrastförhållande till OverlayCardBackground',
'Ram runt textfält. Auto: palette.mid, hålls synlig mot palette.base.','Tunna avdelare mellan kort och paneler. Auto: palette.base blandad mot palette.mid.',
'Ta bort de markerade posterna.','Kopiera de markerade posterna.','Flytta upp de markerade posterna.','Flytta ned de markerade posterna.','Ta bort de markerade posterna.','Kopiera de markerade posterna.','Flytta upp de markerade posterna.','Flytta ned de markerade posterna.','Kalla fram hajen','Något lurar under ytan…'
]
assert len(blank)==len(sv),(len(blank),len(sv))
for x,t in zip(blank,sv):x['target']=t
p.write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
(D/'targets.txt').write_text('\n'.join(x['target'] for x in rows if x['target'] is not None)+'\n')
(D/'lint-catalog.json').write_text(json.dumps([{'id':x['source_id'].split(':s:')[-1],'source':x['source'],'target':x['target']} for x in rows if x['target'] is not None],ensure_ascii=False,indent=2)+'\n')
print('Translated',len(blank),'previously empty strings; remaining empty',sum(not x['target'] for x in rows))
