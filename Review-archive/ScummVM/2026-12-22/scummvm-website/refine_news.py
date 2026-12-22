import json,re
from pathlib import Path
b=Path(__file__).parent
p=b/'news-sv-reviewed-candidate-units.json'
rows=json.loads(p.read_text())
src={x['context']:x for x in json.loads((b/'news-en-units.json').read_text())}
oldsv={x['context']:x for x in json.loads((b/'news-sv-units.json').read_text())}
link_re=re.compile(r'(?<!!)\[([^\]]*)\]\(([^)]*)\)')
# Preserve every href byte-for-byte, in source order. Website links are data, not prose.
for x in rows:
 s='\n'.join(x['source']); t='\n'.join(x['target'])
 sl=link_re.findall(s); tl=link_re.findall(t)
 if len(sl)==len(tl):
  it=iter(u for _,u in sl)
  t=link_re.sub(lambda m: '['+m.group(1)+']('+next(it)+')',t)
  x['target']=[t]
# Restore the missing engine link and repair its broken Markdown.
x=next(x for x in rows if x['context']=='20061117.content')
t='\n'.join(x['target']).replace('[cinematique evo.1] https://sourceforge.net/projects/cine/)', '[cinematique evo.1](https://sourceforge.net/projects/cine/)')
x['target']=[t]
# Context-specific Swedish corrections found in the complete component review.
fix={
'20040401.content': [('SCI- och AGI-linjer','spelserierna SCI och AGI'),('som en plugin','som en insticksmodul')],
'20040727.title': [('Vad har du gjort den här gången, din klåfingriga milquetoast?!','Vad har du gjort nu, din klåfingriga mes?!')],
'20041205.content': [('Hör ni, \n  \n ni undrar säkert alla vad som hände med den där designtävlingen för hemsidan?','Ni undrar säkert vad som hände med designtävlingen för webbplatsen?')],
'20041224.content': None,
'20050804.content': [('Stay tuned for further updates.','Vi återkommer med fler nyheter.')],
'20070103.content': [('15 000+ webbbesökare per dag','över 15 000 webbplatsbesökare per dag')],
'20070216.title': None,
'20120424.content': [('skalare till plugins','bildskalare till insticksmoduler')],
'20120916.content': [('plugin-systemen för scalers','insticksmodulsystemen för bildskalare'),('plugin-system','insticksmodulsystem'),('scalers','bildskalare')],
'20171217.content': None,
'20181210.content': [('bästa nedladdningshastighetmöjliga .','bästa möjliga nedladdningshastighet.')],
'20200504.content': [('plugin-system fungerar','system med insticksmoduler fungerar')],
'20230203.content': [('äventyr 1-12','äventyr 1–12'),('utgåva testing list','testlista inför utgåvan')],
'20241024.title': None,
'20250525.title': [('“Slappin da BASS”','”Slappin da BASS”')],
}
for ctx,repls in fix.items():
 x=next(x for x in rows if x['context']==ctx)
 if repls is not None:
  t='\n'.join(x['target'])
  for a,z in repls:
   if a in t:
    t=t.replace(a,z)
   elif z not in t:
    raise SystemExit(f'Expected source phrase absent in {ctx}: {a!r}')
  x['target']=[t]
# Re-translate damaged 0.7.0 release note.
x=next(x for x in rows if x['context']=='20041224.content')
x['target']=['''Vi är stolta över att kunna meddela att ScummVM 0.7.0 släpps lagom till julafton!

Även om den här versionen inte är lika banbrytande som några av våra tidigare större utgåvor innehåller den flera viktiga förbättringar och nyheter, bland annat:

* Preliminärt stöd för 26 spel från Humongous Entertainment
* Stöd för FLAC-kodade, förlustfria ljudfiler
* Inbyggt stöd för Macintosh-versioner av vissa SCUMM-spel. Det betyder att verktyget ”rescumm” nu i stort sett är överflödigt och att du kan spela de här spelen direkt från originalskivan.
* Jämn horisontell rullning i The Dig, Full Throttle och COMI, i likhet med originalmotorn
* Stöd för komprimerat tal och musik i Broken Sword 1 och 2
* Som vanligt har vi rättat en mängd fel

På [hämtningssidan](/downloads/) finns versionsnyheter, en mer detaljerad ändringslista och länkar för att hämta programmet. Vi rekommenderar alla användare att uppdatera till den senaste versionen.''']
# Make the 2006 engine link valid and restore the href above.
# Retain known game titles in the ScummVM 2.0 supported-games list; repair lost bullets and duplicated names.
x=next(x for x in rows if x['context']=='20171217.content')
t='\n'.join(x['target'])
start=t.index('* *Cranston Manor*')
end=t.index('\n\nDet finns mer än bara nya motorer också!')
games=['Cranston Manor','Full Pipe','Gabriel Knight','Gabriel Knight 2',"King's Quest VII","King's Questions",'Leisure Suit Larry 6 (hi-res)','Leisure Suit Larry 7','Lighthouse','Mixed-Up Mother Goose Deluxe','Phantasmagoria','Phantasmagoria 2',"Plumbers Don't Wear Ties",'Police Quest 4','RAMA','Riven: The Sequel to Myst','Shivers','Space Quest 6','Starship Titanic','The Dark Crystal','Time Zone',"Torin's Passage",'Ulysses and the Golden Fleece']
block='\n'.join('* _'+g+'_' for g in games)
t=t[:start]+block+t[end:]
t=t.replace('23 helt nya gamla spel','23 äldre spel som är nya i ScummVM')
t=t.replace('Våra supercoola kodbidragare','Våra fantastiska kodbidragare')
t=t.replace('tillgänglig för användare av 24 olika språk på jorden','tillgänglig för användare på 24 olika språk')
t=t.replace('Våra extremt snygga bärare och paketerare','Våra fantastiska portningar och paketeringar')
t=t.replace('”slå på ScummVM”','testade ScummVM')
t=t.replace('Ditt stöd betyder mycket. Ni rockar!','Ditt stöd betyder mycket. Ni är bäst!')
t=t.replace('(Och kom ihåg - skamlös plugg -','(Och kom ihåg – en skamlös reklamplugg –')
t=t.replace('Utan vidare, [hämta ner ScummVM 2.0]','Utan vidare omsvep: [hämta ScummVM 2.0]')
t=t.replace('vår gåva från oss till dig denna semestersäsong','vår julklapp till dig')
t=t.replace('Release-teamet, vi säger hej då till nästa gång!','Release-teamet tackar för sig tills nästa gång!')
x['target']=[t]
# Repair phrase in 2024 title and quote marks; preserve title's intentional wordplay.
x=next(x for x in rows if x['context']=='20241024.title'); x['target']=['Kan du skapa fred i … UNREST?']
# Save reviewed candidate and only changed units.
p.write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
delta=[]
for x in rows:
 old=oldsv[x['context']]
 if x.get('target') != old.get('target'):
  delta.append({'id':x['id'],'context':x['context'],'source':src[x['context']]['source'],'old_target':old.get('target',[]),'target':x.get('target',[]),'url':x['url']})
(b/'news-delta-reviewed.json').write_text(json.dumps(delta,ensure_ascii=False,indent=2)+'\n')
print('reviewed delta units',len(delta),'all other units retained',len(rows)-len(delta))
