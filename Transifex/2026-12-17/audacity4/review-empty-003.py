import json
from pathlib import Path
from xml.sax.saxutils import escape
P=Path(__file__).parent;rows=json.loads((P/'api-current.json').read_text())['rows'];pending=[x for x in rows if not isinstance(x.get('target'),dict) or not any(x['target'].values())]
translations={
1:'Samplade om ljudspår',
2:'Konstant effekt',
3:'Välj en Audacity-projektfil (.aup4), så analyserar vi den och hjälper dig att förstå vilka återställningsalternativ som finns.',
4:'Panel: visa/dölj',
5:'Anpassa höjden',
6:'Det återställda projektet klarade inte slutkontrollen och raderades',
7:'Sökväg till projektfil',
8:'Ett annat program ändrade projektet samtidigt',
9:'”%1” innehåller ljud men saknar projektdokument.',
10:'Fäll ihop spår',
11:'Redigerade toningar',
12:'Torrt/vått',
13:'Projektsida',
14:'Distorsionstyp',
15:'Markera klippet före det markerade klippet i spårordningen',
16:'Exportfilens namn måste innehålla %1 när makrot körs på filer',
17:'Minska uppspelningshastigheten',
18:'Klipp:',
19:'alla spår',
20:'Välj utdatamapp',
21:'Minska uppspelningshastigheten',
22:'Redigera längden på uttoningen…',
23:'Begränsning',
24:'Förinställningar:',
25:'Minska höjden på fokuserade eller markerade spår',
26:'”%1”, klipp ”%2”: %3 s till %4 s',
27:'Statistik',
28:'Återställ höjd',
29:'Det inspelade ljudet gick förlorat vid de markerade platserna. Möjliga orsaker:\n\n• Andra program konkurrerar med Audacity om processortid\n• Du sparar direkt på en långsam extern lagringsenhet',
30:'Ange, utöka eller minska spårurvalet med hjälp av spårindex',
31:'Öka spårhöjden',
32:'Variabel: %1',
33:'Konstant: %1',
34:'Saknat ljud ersätts med tystnad av samma längd. Allt annat ljud lämnas oförändrat.',
35:'ta bort %1',
36:'Spår:',
37:'Ljudet från spåren kunde inte läsas eller skrivas. Spåren lämnades oförändrade.',
38:'Exportera projektets ljud som en FLAC-fil',
39:'Anpassat intervall',
40:'I bästa fall återställs hela projektet utan kvalitetsförlust',
41:'INTE KONTROLLERAT',
42:'Ersätter %n saknat block med tystnad…',
43:'Fäll ut hopfällda spår',
44:'Databasstatus',
45:'LFO-frekvens',
46:'Saknade block:',
47:'Det här hittade vi i projektet',
48:'Dölj avancerade detaljer',
49:'Inställningar > Allmänt',
50:'MP3',
}
assert len(pending)>=50 and set(translations)==set(range(1,51));review=[]
for n,t in translations.items():
 x=pending[n-1];forms={'one':t,'other':t} if set(x['source'])=={'one','other'} else {'other':t};basis='Exakt källtext och måltext återanvänd från den granskade Audacity 3-katalogen.' if n==1 else 'Individuell granskning av UI-kontext, Audacity-termer, platshållare och svensk grammatik.'
 # Swedish plural form distinguishes one block from multiple blocks.
 if n==42 and set(x['source'])=={'one','other'}:forms={'one':'Ersätter %n saknat block med tystnad…','other':'Ersätter %n saknade block med tystnad…'}
 review.append({'queue_row':n,'resource_string_id':x['resource_string_id'],'translation_id':x['translation_id'],'resource':x['resource'],'context':x['context'],'source':x['source'],'old':x.get('target') or {},'target':forms,'review_status':'reviewed-pending-api-readback','review_basis':basis})
idx={x['resource_string_id']:i for i,x in enumerate(rows,1)}
for x in review:x['row']=x['resource_row']=idx[x['resource_string_id']]
(P/'review-batch-003.json').write_text(json.dumps(review,ensure_ascii=False,indent=2)+'\n');(P/'reviewed-003-strings.txt').write_text('\n'.join(x['target'].get('other','') for x in review)+'\n')
xml=['<?xml version="1.0" encoding="utf-8"?>','<TS version="2.1" language="sv_SE">','<context><name>Audacity 4 blank targets 101-150</name>']
for x in review:
 src=x['source'];src_text=src.get('other',src.get('one',''));attrs=' numerus="yes"' if set(src)=={'one','other'} else ''
 if set(src)=={'one','other'}:trans='<translation>'+''.join('<numerusform>'+escape(x['target'][k])+'</numerusform>' for k in ('one','other'))+'</translation>'
 else:trans='<translation>'+escape(x['target']['other'])+'</translation>'
 xml.append('<message'+attrs+'><source>'+escape(src_text)+'</source>'+trans+'</message>')
xml+=['</context>','</TS>'];(P/'lint-003.ts').write_text('\n'.join(xml)+'\n');print(json.dumps({'pending_total':len(pending),'batch':len(review),'plural_rows':sum(set(x['source'])=={'one','other'} for x in review),'reuse_rows':sum(x['review_basis'].startswith('Exakt') for x in review)}))
