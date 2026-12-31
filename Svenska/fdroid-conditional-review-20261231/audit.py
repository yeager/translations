from pathlib import Path
import polib,re,json,collections
r=Path(__file__).resolve().parent
base=r.parent/'fdroid-website-readiness-20261231'
patterns=[
 ('unless',r'\bunless\b',r'\b(?:om inte|såvida|så länge|undantag|utan att|kräver|förutom)\b'),
 ('only_if',r'\bonly if\b',r'\b(?:bara om|endast om|enbart om|förutsatt att|kräver)\b'),
 ('at_least',r'\bat least\b',r'\b(?:minst|åtminstone|lägst)\b'),
 ('at_most',r'\bat most\b',r'\b(?:högst|maximalt|max|som mest)\b'),
 ('before',r'\bbefore\b',r'\b(?:innan|före|först|tidigare|för att)\b'),
 ('after',r'\bafter\b',r'\b(?:efter|därefter|sedan|senare|när)\b'),
 ('instead',r'\binstead of\b',r'\b(?:i stället för|istället för|i stället|istället|ersätt\w*)\b'),
 ('must_not',r'\bmust not\b',r'\b(?:får inte|måste inte|ska inte|skall inte|inte|förbjud\w*|otillåten\w*)\b'),
]
tick=chr(96)
def clean(s):
 s=re.sub(tick*3+r'[\s\S]*?'+tick*3+'|'+tick+'[^'+tick+']*'+tick+r'|https?://[^\s)>]+|<[^>]+>',' ',s)
 return s
out=[];counts=collections.Counter()
for file in sorted(base.glob('website-*.sv.po')):
 for i,e in enumerate(polib.pofile(str(file))):
  a,b=clean(e.msgid),clean(e.msgstr)
  if not e.msgstr:continue
  flags=[name for name,en,sv in patterns if re.search(en,a,re.I) and not re.search(sv,b,re.I)]
  if flags:
   counts.update(flags);out.append(dict(component=file.name,index=i,flags=flags,en=e.msgid,sv=e.msgstr))
(r/'candidates.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
print('Kandidater',len(out),dict(counts))
