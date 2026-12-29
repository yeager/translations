import json,subprocess,collections,polib,os
from pathlib import Path
base=Path('weblate-sv-batch-20261228'); out=base/'tools-audit-471'; tmp=Path('/tmp/l10n-checks-472');tmp.mkdir(exist_ok=True)
root=Path('/tmp/sv-review-tools-471')
summary={}
for p in sorted((base/'aligned-candidates-468').glob('*.jsonl')):
 rows=[json.loads(l) for l in p.open()]; po=polib.POFile();po.metadata={'Language':'sv','Content-Type':'text/plain; charset=UTF-8','Plural-Forms':'nplurals=2; plural=(n != 1);'}
 texts=[]
 for i,r in enumerate(rows):
  if not r['source'] or not r['source'][0] or r['candidate'] is None:continue
  c=r['candidate'];s=r['source'];e=polib.POEntry(msgctxt=str(i),msgid=s[0])
  if len(s)>1:
   e.msgid_plural=s[1]
   if isinstance(c,dict):e.msgstr_plural={({'one':0,'other':1}.get(k,int(k) if k.isdigit() else 1)):v for k,v in c.items()}
   else:e.msgstr_plural={0:c,1:c}
  else:e.msgstr=c if isinstance(c,str) else ' / '.join(c.values())
  po.append(e);texts.extend([c] if isinstance(c,str) else list(c.values()))
 name=p.stem;pf=tmp/(name+'.po');po.save(str(pf));tf=tmp/(name+'.txt');tf.write_text('\n'.join(texts))
 commands={
 'lint':['/usr/bin/python3',str(root/'l10n-lint/l10n_lint.py'),'--no-terminology','--format','json',str(pf)],
 'hunspell':['hunspell','-p','/dev/null','-d',str(root/'hunspell-sv/sv_SE'),'-l',str(tf)],
 'svlang':['svlang','--json','skrivregler','--file',str(tf)],
 'svengelska':['svlang','--json','svengelska','--file',str(tf)],
 'msgfmt':['msgfmt','--check','-o','/dev/null',str(pf)]}
 summary[name]={}
 for label,cmd in commands.items():
  try:
   x=subprocess.run(cmd,capture_output=True,timeout=240)
   (out/(name+'-'+label+'.out')).write_bytes(x.stdout)
   (out/(name+'-'+label+'.err')).write_bytes(x.stderr)
   summary[name][label]={'exit':x.returncode,'stdout_bytes':len(x.stdout),'stderr_bytes':len(x.stderr)}
  except subprocess.TimeoutExpired:summary[name][label]={'timeout':True}
  print(name,label,summary[name][label],flush=True)
 (out/'checks-summary.json').write_text(json.dumps(summary,indent=2))
