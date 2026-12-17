import json
from pathlib import Path
from xml.sax.saxutils import escape
P=Path(__file__).parent;rows=json.loads((P/'api-current.json').read_text())['rows'];reviewed=json.loads((P/'reviewed-rows-all.json').read_text());known={x['resource_string_id'] for x in reviewed};pending=[x for x in rows if (not isinstance(x.get('target'),dict) or not any(x['target'].values())) and x['resource_string_id'] not in known]
translations={1:'%1 + %2 s',2:'Pausad',3:'Det gick inte att mixa ned till mono',4:'spår %1–%2',5:'Återställ…',6:'Det finns inte tillräckligt med ledigt diskutrymme eller så saknas skrivbehörighet',7:'Mixa ihop de två kanalerna i de markerade stereospåren till ett spår',8:'Återställ spårhöjden',9:'Slut (sekunder)',10:'Välj en återställningsmetod',11:'förskjutning',12:'Ange uppspelningshastighet',13:'Spårintervall',14:'Integritetskontroll:',15:'Växla mellan normal hastighet och den senast inställda hastigheten',16:'WAV',17:'Växla normal uppspelningshastighet',18:'Öppna projektet och kontrollera vad som saknas. Om viktigt innehåll inte har återställts kan du prova en annan metod.',19:'Okänt exportformat: %1',20:'%n klipp',21:'Återställ standardhöjden på alla spår',22:'Skicka diagnostikrapport',23:'Uttoningstypen har ändrats',24:'Till',25:'Föräldralösa block:',26:'Uttoning',27:'3. Databasåterställning',28:'Fördela visningshöjden jämnt mellan alla spår',29:'Det gick inte att läsa projektfilen.\nFöljande kommando misslyckades:\n\n%1',30:'Avklingningsfaktor',31:'Saknade block',32:'Ett internt fel avbröt återställningsverktyget',33:'1. Förlustfri återställning',34:'Audacity-projekt',35:'Analysen misslyckades',36:'Exportera som MP3 med inställningar',37:'Analysen är klar',38:'Fäll ihop de fokuserade eller markerade spåren',39:'Bithastighetsläge',40:'Spela upp från början',41:'%n spår',42:'%n klipp'}
assert len(pending)==42 and set(translations)==set(range(1,43));review=[]
for n,t in translations.items():
 x=pending[n-1]; forms={'one':t,'other':t} if set(x['source'])=={'one','other'} else {'other':t}
 if n==41: forms={'one':'%n spår','other':'%n spår'}
 if n==42: forms={'one':'%n klipp','other':'%n klipp'}
 review.append({'queue_row':n,'resource_string_id':x['resource_string_id'],'translation_id':x['translation_id'],'resource':x['resource'],'context':x['context'],'source':x['source'],'old':x.get('target') or {},'target':forms,'review_status':'reviewed-pending-api-readback','review_basis':'Individuell granskning av UI-kontext, Audacity-termer, platshållare och svensk grammatik.'})
idx={x['resource_string_id']:i for i,x in enumerate(rows,1)}
for x in review:x['row']=x['resource_row']=idx[x['resource_string_id']]
(P/'review-batch-005.json').write_text(json.dumps(review,ensure_ascii=False,indent=2)+'\n');(P/'reviewed-005-strings.txt').write_text('\n'.join(x['target'].get('other','') for x in review)+'\n');xml=['<?xml version="1.0" encoding="utf-8"?>','<TS version="2.1" language="sv_SE">','<context><name>Audacity 4 blank targets 201-242</name>']
for x in review:
 src=x['source'];src_text=src.get('other',src.get('one',''));attrs=' numerus="yes"' if set(src)=={'one','other'} else ''
 if set(src)=={'one','other'}:trans='<translation>'+''.join('<numerusform>'+escape(x['target'][k])+'</numerusform>' for k in ('one','other'))+'</translation>'
 else:trans='<translation>'+escape(x['target']['other'])+'</translation>'
 xml.append('<message'+attrs+'><source>'+escape(src_text)+'</source>'+trans+'</message>')
xml+=['</context>','</TS>'];(P/'lint-005.ts').write_text('\n'.join(xml)+'\n');print(json.dumps({'pending_total':len(pending),'batch':len(review),'plural_rows':sum(set(x['source'])=={'one','other'} for x in review)}))
