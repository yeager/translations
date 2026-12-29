import json,polib,collections
a=json.load(open('semantic-risk-447.json'))
fix={
23:'inga körbara sökvägar hittades, avslutar...',
26:"VARNING\n\nVill du verkligen radera arbetsytan '%s'?\n\nOm XMP-skrivning inte är aktiverad går redigeringsarbetet förlorat.",
30:'fel – antalet rader för 3dl-LUT är felaktigt',
31:"Läget 'nej' påverkar global och lokal kontrast (säkert om du bara ökar kontrasten)\n'guidat filter' påverkar bara global kontrast och försöker bevara lokal kontrast\n'genomsnittligt guidat filter' är det geometriska medelvärdet av metoderna 'nej' och 'guidat filter'\n'EIGF' (exponeringsoberoende guidat filter) är ett guidat filter som är exponeringsoberoende och jämnar ut skuggor och högdagrar på samma sätt (till skillnad från guidat filter, som jämnar ut högdagrar mindre)\n'genomsnittligt EIGF' är det geometriska medelvärdet av metoderna 'nej' och 'exponeringsoberoende guidat filter'",
76:'{actor} ändrade den till icke-konfidentiell',
88:'Oroa dig inte – du kan alltid lägga till fler senare.',
94:'Ange ett helt antal värdebevis mellan 0 och 100 000 (minst 1 vid inlösen).',
95:'Kopiera högst 5 000 tilldelningar av värdebevis. Begränsa målurvalet eller kopiera utan tilldelningar.',
}
outputs={}
for i,t in fix.items():
 x=a[i];f=x['file'];outputs.setdefault(f,[]).append((x,t))
log=[]
for f,items in outputs.items():
 latest={'darktable-context-418.po':'darktable-context-431.po','openhangar-weblate-441.po':'openhangar-weblate-441.po','meadow-context-433.po':'meadow-context-433.po'}[f]
 p=polib.pofile(latest);d=polib.POFile();d.metadata=p.metadata
 for x,t in items:
  matches=[e for e in p if e.msgid==x['source'] and e.msgstr==x['target']]
  assert len(matches)==1,(f,x['source'][:40],len(matches))
  e=matches[0];e.msgstr=t;d.append(e)
  log.append({'file':f,'source':e.msgid,'before':x['target'],'after':t})
 name=f.split('-')[0];p.save(name+'-context-448.po');d.save(name+'-delta-448.po')
json.dump(log,open('semantic-fixes-448.json','w'),ensure_ascii=False,indent=2)
open('semantic-fixes-448.txt','w').write('\n'.join(x['after'] for x in log)+'\n')
