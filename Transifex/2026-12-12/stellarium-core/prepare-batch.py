import json,pathlib
D=pathlib.Path(__file__).parent
old=pathlib.Path('/home/yeager/Dokument/ChatGPT/l10n/.work-translations-main-20261208/Transifex/2026-12-11/stellarium/unreviewed-core-20261212.json')
rows=json.loads(old.read_text())
fix={
0:'Teckenförklaring',
89:'I den här himmelskulturen ligger den inom området för',
91:'Aktuell tid',
95:'Utforskning och urval',
96:'Uppläsning av stjärnbildens namn',
101:'Det gick inte att tolka index.json: %1',
104:'Följande avsnitt på toppnivå i description.md kändes inte igen och har slagits samman med beskrivningen. Granska dem och flytta innehållet till lämpligt avsnitt:\n\n%1',
110:'Himmelskulturens beskrivning är inte fullständig. Följande fält är felaktigt eller ofullständigt ifyllda:\n',
111:'Himmelskulturens område är inte fullständigt. Rita minst en polygon på fliken Geografisk plats.',
115:'Stjärnans identifierare måste vara ett HIP-nummer (t.ex. 1234 eller HIP 1234 A) eller ett Gaia DR3-ID (t.ex. Gaia DR3 1234567890).',
116:'Du måste fylla i fältet ”engelska”.',
118:'Vill du spara posten ändå?',
123:'Inget objekt är valt i Stellarium just nu.',
124:'Kontroller:\nVänster/höger musknapp: Ange en ny vertex för den aktiva polygonen\nSKIFT + vänster musknapp/mittenknapp: Navigera på kartan\nDubbelklicka med höger musknapp: Spara den aktiva polygonen\nCTRL + Z/DELETE: Ta bort den aktiva polygonens senaste punkt\nESC: Ta bort alla punkter i den aktiva polygonen\nRulla uppåt/nedåt: Zooma in/ut på kartan\nCTRL + rullning: Finjustera zoomningen',
126:'Himmelskulturens katalog är en symbolisk länk. Export till symboliska länkar stöds inte. Lös upp länken innan du exporterar.',
129:'Det gick inte att skriva till index.json.',
130:'Det gick inte att skapa ett GeoJSON-dokument för himmelskulturen.',
131:'Det gick inte att öppna territory.geojson för skrivning.',
132:'Det gick inte att skriva till territory.geojson.',
133:'Det gick inte att säkerhetskopiera den befintliga himmelskulturen. Den lämnades oförändrad.',
134:'Det gick inte att ersätta den befintliga himmelskulturen. Den återställdes från säkerhetskopian.',
135:'Det gick inte att ersätta eller återställa den befintliga himmelskulturen. Originalet finns på %1 och den nya exporten på %2.',
136:'Himmelskulturen har exporterats till %1',
137:'Originalet säkerhetskopierades till %1',
139:'Översättning av namnets betydelse. Den visas på användarens språk.',
141:'Stjärnbildens identifierare. Ta inte med ”CON” eller himmelskulturens namn.',
144:'Namn på originalspråket:',
147:'Vägledning för uttal eller translitterering med latinska tecken, t.ex. pinyin för kinesiska.',
149:'Vetenskaplig translitterering med latinska tecken där det är tillämpligt. Den ska inte översättas eller anpassas efter användarens språkkonventioner, men kan innehålla utökade diakritiska tecken.',
151:'Uttal med det internationella fonetiska alfabetet (IPA). Det ska inte översättas eller anpassas efter användarens språkkonventioner.',
160:'Engelskt',
161:'Originalspråkligt',
162:'Uttala',
163:'Postfält',
170:'Hämta typ, identifierare och engelskt namn från det valda objektet',
173:'Originalspråk:',
176:'Uttalsguide med latinska tecken (t.ex. pinyin)',
177:'Vetenskaplig translitterering (t.ex. Wylie för tibetanska)',
179:'Kommaseparerade referensnummer (t.ex. 1, 3, 5)',
180:'Synlighet (endast planeter):',
192:'Antal digitaliserade polygoner:',
201:'Dölj insticksmodulen för att fortsätta senare, eller stäng den utan att spara himmelskulturen?',
202:'Dölj redigeraren',
204:'Stäng inte',
205:'en ytformation'
}
selected=[]
for i,r in enumerate(rows):
 if i!=0 and i<89:continue # defer constellation names
 prev=r['target_forms']
 form='other'
 target=dict(prev)
 if i in fix:target[form]=fix[i]
 selected.append({**r,'reviewed_target_forms':target,'reviewed_target':target.get('other',''),'review_basis':'manual_line_review','reviewer_note':'Manuellt radgranskad mot källtext, UI-kontext och svensk terminologi.' if i in fix else 'Manuellt radgranskad; befintlig översättning behålls.'})
# Apply punctuation-safe corrections by exact source string after selection (index map above is in batch space).
source_fix={
'Sky culture exported successfully to %1':'Himmelskulturen har exporterats till %1',
'The original sky culture was backed up to %1':'Originalet säkerhetskopierades till %1',
'Fill Type, Identifier and English name from the currently selected object':'Hämta typ, identifierare och engelskt namn från det valda objektet',
'Latin-character pronunciation guide (e.g. Pinyin)':'Uttalsguide med latinska tecken (t.ex. pinyin)',
'Scientific transliteration (e.g. Wylie for Tibetan)':'Vetenskaplig translitterering (t.ex. Wylie för tibetanska)',
'Comma-separated reference numbers (e.g. 1, 3, 5)':'Kommaseparerade referensnummer (t.ex. 1, 3, 5)'
}
for r in selected:
 if r['source'] in source_fix:
  r['reviewed_target_forms']['other']=source_fix[r['source']]
  r['reviewed_target']=source_fix[r['source']]
D.joinpath('reviewed-core-candidates.json').write_text(json.dumps(selected,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'selected':len(selected),'changed':len(fix),'ids':[x['translation_id'] for x in selected if x['target_forms']!=x['reviewed_target_forms']]},ensure_ascii=False))
