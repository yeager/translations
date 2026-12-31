from pathlib import Path
import json,re
w=Path(__file__).resolve().parent
fix={
's1686':'Vissa modellfiler saknas. Öppna modellen under Modeller och läs in den där för att hämta filerna igen.',
's2726':'Välj vad assistenten får använda i dina chattar. En ändring gäller från ditt nästa meddelande. I läget Fråga först behöver allt som ändrar något på datorn ditt godkännande.',
's2766':'Assistenten kan öppna sidor, klicka och skriva i {0}. I läget Fråga först behöver varje åtgärd ditt godkännande.',
's7403':'I läget Fråga först frågar assistenten en gång per chatt innan den söker på webben eller öppnar en webbsida. Aktivera detta för att slippa frågan.',
's9036':'Öppna modellen under Modeller och läs in den där för att hämta filerna. Filer som redan finns behålls. Om samma filer visas igen öppnar du Detaljer och delar dem när du ber om hjälp.',
's9044':'Det här målet stötte på samma fel flera gånger, så jag pausade det. Granska de sista stegen och åtgärda hindret. Skriv /goal resume för att fortsätta.',
's2463':'{0} fil{1} hoppades över. Lägg till högst 64 textfiler med totalt 256 KB text. Foton och PDF-filer kan öppnas separat.',
'sav02':'Chattlagringen är full. Ändringar i {0} chattar finns bara i det här fönstret. Frigör diskutrymme och håll Strata öppet medan det försöker igen.'
}
for i in [*range(6,26)]:
 p=w/str(i)/'merged';d=json.loads(p.read_text());hit=d.keys()&fix.keys()
 if hit:
  d.update({k:fix[k] for k in hit});p.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n')
# Keep the Swedish catalog generator output in sync with upstream families.
p=w/'3/merged';s=p.read_text()
s=s.replace("import files from '../locales/files-sv.json';","import files from '../locales/files-sv.json';\nimport hist from '../locales/hist-sv.json';\nimport live from '../locales/live-sv.json';\nimport words from '../locales/words-sv.json';")
s=s.replace('...gtui,...files}', '...gtui,...files,...hist,...live,...words}')
p.write_text(s)
