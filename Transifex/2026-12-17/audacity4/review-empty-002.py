import json
from pathlib import Path
from xml.sax.saxutils import escape
P=Path(__file__).parent;rows=json.loads((P/'api-current.json').read_text())['rows'];pending=[x for x in rows if not isinstance(x.get('target'),dict) or not any(x['target'].values())]
translations={
1:'Intoningstypen har ändrats',
2:'Exportera som FLAC med inställningar',
3:'Återställningen misslyckades',
4:'Mixade och renderade %n spår till ett nytt monospår',
5:'Redigera längden på intoningen…',
6:'Markera spår',
7:'Markera tid',
8:'Ditt projekt har analyserats. Granska problemen nedan och fortsätt med återställningen.',
9:'Projektet har inte sparats',
10:'Återställningsförsöket är klart. Öppna projektet och kontrollera om det lyckades.',
11:'Ta bort uttoning',
12:'Panel: öppna',
13:'Markera ett tidsintervall och spår i ett steg',
14:'Återställningen skapar en ny fil. Originalfilen lämnas orörd, så du kan tryggt prova olika metoder.',
15:'Uppspelningshastighet',
16:'Relativt till',
17:'Projektets slut',
18:'Form',
19:'Uppladdningen avbröts',
20:'Uppspelning i vald hastighet',
21:'Antal spår',
22:'Mixat',
23:'Genomsnitt: %1',
24:'Öka uppspelningshastigheten',
25:'Ett klipp har negativ längd efter trimning',
26:'Spårhöjd',
27:'Kvadratrot',
28:'Spela in på ett nytt spår eller på det aktuella spåret om ”Spela in på nytt spår” är aktiverat i Inställningar',
29:'Återställ ett skadat projekt',
30:'Ogg Vorbis',
31:'Fäll ut spår',
32:'Hör andra spår under inspelning (överdubb)',
33:'Stegtypen ”%1” är inte tillgänglig',
34:'spår %1',
35:'Redigera toningarna för markerade klipp',
36:'Det inspelade ljudet gick förlorat',
37:'Visa avancerade detaljer',
38:'Exportera projektets ljud som en MP3-fil',
39:'Projektets samplingsfrekvens',
40:'Redigera toningar',
41:'Föräldralösa block',
42:'Återställ höjden på alla hopfällda spår till den de hade före hopfällningen',
43:'Nivåutjämningsgrad',
44:'Analyserar projektet',
45:'Utgångsförstärkning',
46:'%1 till %2',
47:'Panel: öppna',
48:'(ändrad)',
49:'Ändra samplingsfrekvensen för de markerade spåren',
50:'Öka höjden på alla spår',
}
assert len(pending)>=50 and set(translations)==set(range(1,51));review=[]
for n,t in translations.items():
 x=pending[n-1];forms={'one':t,'other':t} if set(x['source'])=={'one','other'} else {'other':t};review.append({'row':None,'queue_row':n,'resource_string_id':x['resource_string_id'],'translation_id':x['translation_id'],'resource':x['resource'],'context':x['context'],'source':x['source'],'old':x.get('target') or {},'target':forms,'review_status':'reviewed-pending-api-readback','review_basis':'Individuell granskning av UI-kontext, Audacity-termer, platshållare och svensk grammatik.'})
idx={x['resource_string_id']:i for i,x in enumerate(rows,1)}
for x in review:x['row']=x['resource_row']=idx[x['resource_string_id']]
(P/'review-batch-002.json').write_text(json.dumps(review,ensure_ascii=False,indent=2)+'\n');(P/'reviewed-002-strings.txt').write_text('\n'.join(x['target'].get('other','') for x in review)+'\n')
xml=['<?xml version="1.0" encoding="utf-8"?>','<TS version="2.1" language="sv_SE">','<context><name>Audacity 4 blank targets 51-100</name>']
for x in review:
 src=x['source'];src_text=src.get('other',src.get('one',''));attrs=' numerus="yes"' if set(src)=={'one','other'} else ''
 if set(src)=={'one','other'}:trans='<translation>'+''.join('<numerusform>'+escape(x['target'][k])+'</numerusform>' for k in ('one','other'))+'</translation>'
 else:trans='<translation>'+escape(x['target']['other'])+'</translation>'
 xml.append('<message'+attrs+'><source>'+escape(src_text)+'</source>'+trans+'</message>')
xml+=['</context>','</TS>'];(P/'lint-002.ts').write_text('\n'.join(xml)+'\n');print(json.dumps({'pending_total':len(pending),'batch':len(review),'plural_rows':sum(set(x['source'])=={'one','other'} for x in review)}))
