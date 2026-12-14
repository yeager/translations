import json
from pathlib import Path
D=Path(__file__).parent
U=json.loads((D/'unique-rows.json').read_text()); by={x['index']:x for x in U}
fixes={
3:('Du kan importera högst 30 bilder. Försök igen!','Tydligare begränsning och två fullständiga meningar.'),
5:('Oskärpa','Verktyget tillämpar oskärpa; sudda antyder att något raderas.'),
9:('Alfa','Svensk stavning av färgkanalens namn.'),
13:('Beskär (C)','Beskär är den svenska termen för crop.'),
20:('Suddgummi (E)','Verktygsnamnet är ett substantiv; samma term som i den tidigare granskade Eraser-raden.'),
27:('pixlar','Samma svenska term som i övriga exportfält.'),
50:('%1 \n finns redan. Vill du ersätta den?','Bevarar den inledande radbrytningen och gör filreferensen tydlig.'),
51:('Ange minst en pixel.','Naturlig instruktion i stället för ordagrann översättning.'),
53:('Blyertspenna (P)','Korrigerar felaktig/avhuggen översättning av pencil.'),
56:('Vattenfärg','Befintlig korrekt term behålls.'),
57:('Kalligrafipenna','Korrekt svensk sammansättning.'),
58:('Vaxkrita','Precis term för crayon-verktyget.'),
61:('Rotera 90° moturs','Översätter CCW och behåller den numeriska vinkeln.'),
62:('Rotera 90° medurs','Översätter CW och behåller den numeriska vinkeln.'),
65:('Anpassa automatiskt','Naturlig svensk UI-term för auto fit.'),
70:('Uddar','I stjärnverktyget avser points stjärnuddar, inte poäng.'),
73:('Fyllning','Kontrollens etikett anger fyllningsinställningen.'),
81:('Teckenvikt','Förtydligar font weight för textverktyget.'),
91:('Spara det aktuella innehållet?','Korrigerar kongruensfelet de nuvarande innehållet.'),
92:('Öppnar…','Svensk ellips.'),
93:('Sparar…','Svensk ellips.'),
94:('Filen är skadad och kan inte öppnas.','Naturligare felmeddelande.'),
96:('Det går inte att öppna ”%1”: filformatet stöds inte.','Korrigerar grammatik och återger unsupported file format korrekt.'),
97:('Filnamnet får inte innehålla \\/:*?"<>|','Bevarar även omvänt snedstreck i listan över förbjudna tecken.'),
98:('Det går inte att öppna filen ”%1” med enbart skrivbehörighet.','Skrivskyddad betyder read-only och är motsatsen till write-only.'),
99:('Filen är skrivskyddad. Spara den under ett annat namn.','Rättar särskrivning och delar upp felmeddelandet.'),
100:('Du har inte behörighet att spara filer här. Välj en annan plats och försök igen.','Naturligare och tydligare felmeddelande.'),
}
# Index 56 was checked and approved; don't include it as a change.
fixes.pop(56)
out=[]
for i,(target,reason) in fixes.items():
 x=by[i];out.append({'index':i,'source':x['source'],'context':x['context'],'previous_variants':x['target_variants'],'target':target,'reason':reason})
(D/'review-corrections-001-100.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
(D/'reviewed-unique-indexes.json').write_text(json.dumps(list(range(1,101)),indent=2)+'\n')
print('reviewed',100,'unique groups; changed',len(out))
