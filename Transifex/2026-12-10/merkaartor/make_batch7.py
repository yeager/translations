import json
from pathlib import Path
base=Path(__file__).parent
rows=json.loads((base/'live-current.json').read_text())
blank=[x for x in rows if not x['target'].strip()][:60]
targets=[
'Autentiserar','Autentiserad','Misslyckades','Noder','Fyll med korrigeringssymbol','Interiör','Exteriör','Rita markeringar för trafikriktning',
'Det här fotot innehåller inga geotaggar i EXIF-data.\nVad vill du göra nu?','Försök matcha mot en spårnod','Tillåt att noder/vägar skapas i markeringsläget','Ändrade objekt','Rendering','Alternativ','Ingen kantutjämning vid panorering',
'<html><head/><body><p>Om det här är aktiverat använder trådramåtergivningen (Visa–Trådram) den aktuella stilen för färger och fyllning. Endast den fasta linjebredden används.</p></body></html>',
'Använd aktuell stil för trådramåtergivning','Redigering','Snabbredigering','Redigering med trådram','Redigering med fullständig återgivning','XAPI','Läs in malldokument automatiskt','Zooma ut/in (%)','Separat flyttläge','Använd virtuella noder (kräver en ny session)','…','Enkelt utseende för GPX-spår','Programmet kan behöva startas om för att ändringarna ska börja gälla.','Kantutjämning','Mapp för anpassade stilar','Inga stilar för spårlager','Taggmall','OSM-API (ange inte /api/0.6/)','Nominatim (geografisk sökning)','Extrahera öppnade spår automatiskt','Spårlager skrivskyddade som standard','Koppla inte ihop GPX-noder som ligger mer än (km; 0 stänger av)','GDAL','Bekräfta projektion','GPS-indata','Seriell','Använd proxy','Nätverkstimeout (sek):','JOSM-kompatibel lokal server på port 8111','Bakgrundsbild','Tile-cache (inte aktiv för Yahoo! på grund av juridiska begränsningar)','Cachemapp','Cachestorlek (MB; 0 stänger av)','Lägg automatiskt till taggen ”source” när objekt skapas ovanpå en bakgrundskarta','Välj malldokument','Merkaartor-dokument (*.mdc)','Ange projektion','Dokument','Fördefinierad','Standard (EPSG:...)','Anpassad PROJ4 (+proj=...)','WKT','Fel i WKT-strängen','Det går inte att exportera till PROJ4-formatet']
assert len(blank)==len(targets)==60
for row,target in zip(blank,targets):row['target']=target
(base/'batch-007.json').write_text(json.dumps(blank,ensure_ascii=False,indent=2)+'\n')
(base/'batch-007-targets.txt').write_text('\n'.join(x['target'] for x in blank)+'\n')
# minimal PO for tools
po=['msgid ""','msgstr ""','"Language: sv\\n"','"Content-Type: text/plain; charset=UTF-8\\n"','']
for x in blank:
 def q(s):return '"'+s.replace('\\','\\\\').replace('"','\\"').replace('\n','\\n"\n"')+'"'
 po+=['msgid '+q(x['source']),'msgstr '+q(x['target']),'']
(base/'batch-007-review.po').write_text('\n'.join(po))
print('wrote batch 7',len(blank))
