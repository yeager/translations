import json,pathlib,subprocess,csv,re
D=pathlib.Path(__file__).parent
files=sorted((D/'gameplane-reviewed').glob('*/sv.json'))
flat={};pairs=[]
for f in files:
 src=json.loads((D/'blocked-sources/gameplane'/f.parent.name/'source.export').read_text())
 trg=json.loads(f.read_text())
 assert set(src)==set(trg)
 flat[f.parent.name]={k:v['defaultMessage'] for k,v in trg.items()}
 pairs.extend((src[k]['defaultMessage'],v['defaultMessage']) for k,v in trg.items())
(D/'gameplane-flat.json').write_text(json.dumps(flat,ensure_ascii=False,indent=2))
text='\n'.join(t.replace('\n',' ') for _,t in pairs)
(D/'gameplane-text.txt').write_text(text)
r=subprocess.run(['hunspell','-d','sv_SE','-l'],input=text,capture_output=True,text=True,check=True)
(D/'gameplane-hunspell.txt').write_text('\n'.join(sorted(set(r.stdout.splitlines()))))
r=subprocess.run(['svlang','--json','check','--text',text],capture_output=True,text=True,check=False)
(D/'gameplane-svlang.json').write_text(r.stdout)
tm=json.loads((D/'tm-all-consensus.json').read_text())
with open('/home/yeager/Dokument/ChatGPT/Ubuntu/gonnect-sv-review/swedish-foss-terminology/termbank-flat.csv') as f:terms=list(csv.DictReader(f))
hits=[]
for s,t in pairs:
 if s in tm:hits.append({'source':s,'translation':t,'memory':tm[s].get('sv')})
(D/'gameplane-tm-check.json').write_text(json.dumps(hits,ensure_ascii=False,indent=2))
hints=[]
for s,t in pairs:
 for row in terms:
  a,b=row.get('source','').strip(),row.get('canonical','').strip()
  if len(a)>4 and b and a.casefold() in s.casefold() and b.casefold() not in t.casefold():
   try:confidence=float(row['confidence'])
   except ValueError:continue
   if confidence>=.99:hints.append({'source_term':a,'canonical':b,'source':s,'translation':t})
(D/'gameplane-term-hints.json').write_text(json.dumps(hints,ensure_ascii=False,indent=2))
print('pairs',len(pairs),'TM hits',len(hits),'term hints',len(hints))
