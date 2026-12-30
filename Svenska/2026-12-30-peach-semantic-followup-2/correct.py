from pathlib import Path
import json
p=Path(__file__).parent
target=p/'inputs/delta.json'
rows=json.loads(target.read_text())
replacements={
'errors.javdbPublic.unavailable':'Metadata hittades inte. Försök igen senare',
'repair_entity_links.description':"""Granska `entity_link` i hela databasen och gör en plan för de slags rättelser som kan bekräftas.

På en skådespelerskas profilsida öppnade användaren en officiell länk och hamnade på byråns övergripande lista över modeller. Länken gav status 200, sidan hade bilder och tillhörde verkligen byrån. Inget såg fel ut från serverns sida. Användaren bad att alla länkar skulle kontrolleras och rättas, så skriptet granskar hela databasen efter typ av länk i stället för att välja ut enstaka länkar.

## Fyra slags problem med olika åtgärder

- **Katalogsidor**: länken går till en översikt över vilka som finns där. Åtgärden är att hitta personens egen sida via namnet i webbplatsens index.
- **Söksidor**: webbplatsens sökning får avgöra vem personen är. Länken ersätts med direktlänken bara när databasen innehåller personens id på webbplatsen. Utan id markeras den med `保留检索页` för användaren, och **ingen direktadress byggs av namnet**. En konstruerad adress som ger 404 är det bättre utfallet. Det verkliga problemet är en adress som öppnar någon annans sida.
- **Vanlig http**: uppgraderas när webbplatsen erbjuder https.
- **Oavkodade HTML-entiteter**: `model.php?alias=x&amp;id=176` kom från en adress som kopierats ur sidkällan tillsammans med `&amp;`. Servern får då en parameter som heter `amp;id`, och `id` går förlorat.

Flera länkar till samma webbplats för samma entitet rapporteras bara. De kan avse två konton för samma person eller tillhöra någon annan. I båda fallen behöver en människa granska dem innan någon länk tas bort.

## Kravet på varje ny adress

Den nya adressen måste ge status 200, **och** sidans titel måste identifiera personen. Titelkontrollen får inte hoppas över. Listsidor ger också 200, och utan kontrollen skulle en hel grupp personer kunna få samma listadress som alla ”fungerar bra”.

När bara protokollet byts eller HTML-entiteter avkodas leder den gamla och den nya adressen till samma sida. Titeln behöver då inte innehålla personens namn, eftersom bloggtitlar ofta är avsnittsnamn. Kontrollen blir i stället att den nya adressens titel är exakt densamma som den gamlas. Det är ett starkare belägg för att det är samma sida än ett namn. Om inget av kraven uppfylls registreras det som `未取得` och tas inte med i planen.

Hastighetsbegränsningen följer `peach-batch-jobs`. Minst `--interval` sekunder ska gå mellan två begäranden till samma domän. `--max-requests` sätter en gräns för hela körningen, och hämtade sidor sparas i cache under körningen eftersom dussintals länkar kan dela samma indexsida.
"""
}
from reflow import reflow
changes=[]
for r in rows:
 if r['key'] in replacements:
  if r['key']=='repair_entity_links.description': replacements[r['key']]=reflow(r['source_english'],replacements[r['key']])
  changes.append({'component':r['component'],'key':r['key'],'source':r['source_english'],'before':r['after'],'after':replacements[r['key']]})
  r['after']=replacements[r['key']]
assert len(changes)==len(replacements)
target.write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
(p/'changes.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2)+'\n')
