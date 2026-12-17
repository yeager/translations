import json
from pathlib import Path
from xml.sax.saxutils import escape
P=Path(__file__).parent
rows=json.loads((P/'api-current.json').read_text())['rows'];registry=json.loads((P/'reviewed-rows-all.json').read_text());known={x['resource_string_id'] for x in registry};rest=[x for x in rows if x['resource_string_id'] not in known];assert len(rest)>=50
fixes={
 1:'Klipptiteln ändrades',
 2:'Spårtiteln ändrades',
 3:'Stoppa den tidsinställda inspelningen',
 6:'Fäll ihop alla spår',
 16:'Välkommen till Mastering MuseScore – den mest heltäckande resursen för att lära sig använda världens mest populära notskriftsprogram! Jag heter Marc Sabatella och har hjälpt till att utveckla, stödja och sprida MuseScore sedan den första versionen släpptes för över tio år sedan.\n\nOavsett om du just har börjat använda notskriftsprogram eller är en van användare som vill utforska avancerad notgravering och uppspelningsteknik, tar min huvudkurs på nätet, Mastering MuseScore, upp allt du behöver veta för att få ut så mycket som möjligt av MuseScore.\n\nMastering MuseScore har också en engagerad gemenskap av musiker, med diskussionsforum, direktsändningar och andra kurser och tjänster som hjälper dig att skapa din bästa musik. Ta chansen att lära dig MuseScore av en av programmets mest erkända experter!\n\n(Obs! Mastering MuseScore finns endast på engelska)',
 21:'Layouten liknar i hög grad den i Audacity 3',
 22:'När du klistrar in ljud flyttas alla klipp på alla spår',
 26:'Aktivera ljudstyrd inspelning',
 30:'Kassera',
 31:'Aktivera högkontrastläge',
 34:'Visa ångrahistoriken för notgraveringen',
 36:'Dela klipp vid tystnader',
 39:'Spårnamn',
 40:'Fördröjning före efterklang',
 45:'Det gick inte att öppna filen: %1',
 48:'Lägger till rymd eller en ”hallklang”',
 49:'Ta bort och stäng mellanrummet på det här spåret',
 50:'Tillämpa förinställning',
}
batch=[]
for i,x in enumerate(rest[:50],1):
 old=x['target'];target=dict(old)
 if i in fixes:target['other']=fixes[i]
 batch.append({'row':None,'queue_row':i,'resource_string_id':x['resource_string_id'],'translation_id':x['translation_id'],'resource':x['resource'],'context':x['context'],'source':x['source'],'old':old,'target':target,'review_status':'reviewed-pending-api-readback','review_basis':'Individuell radgranskning av betydelse, gränssnittskontext, svenska termer, platshållare och interpunktion.'})
idx={x['resource_string_id']:i for i,x in enumerate(rows,1)}
for x in batch:x['row']=x['resource_row']=idx[x['resource_string_id']]
(P/'review-batch-040.json').write_text(json.dumps(batch,ensure_ascii=False,indent=2)+'\n');(P/'reviewed-040-strings.txt').write_text('\n'.join(x['target'].get('other','') for x in batch)+'\n')
xml=['<?xml version="1.0" encoding="utf-8"?>','<TS version="2.1" language="sv_SE">','<context><name>Audacity 4 reviewed batch 040</name>']
for x in batch:
 source=x['source'].get('other',x['source'].get('one',''));target=x['target'].get('other',x['target'].get('one',''));xml.append('<message><source>'+escape(source)+'</source><translation>'+escape(target)+'</translation></message>')
xml+=['</context>','</TS>'];(P/'lint-040.ts').write_text('\n'.join(xml)+'\n')
print(json.dumps({'batch':len(batch),'changed':sum(x['old']!=x['target'] for x in batch)}))
