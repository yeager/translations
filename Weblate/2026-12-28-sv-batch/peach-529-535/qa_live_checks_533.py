import pathlib,json,polib,collections,re,subprocess,csv
b=pathlib.Path(__file__).parent;o=b/'live-checks-522';root=pathlib.Path('/tmp/sv-review-tools-471')
po=polib.POFile();po.metadata={'Project-Id-Version':'Weblate live checks','Language':'sv','Content-Type':'text/plain; charset=UTF-8','Plural-Forms':'nplurals=2; plural=(n != 1);'}
summary={};texts=[]
rx=re.compile(r'\{\{[^{}]+\}\}|\{[a-zA-Z_][\w, .:-]*\}|%\([^)]+\)[a-z]')
for f in sorted(o.glob('*.json')):
 rows=json.loads(f.read_text());c=collections.Counter()
 for x in rows:
  s=x['source'] or [];t=x['target'] or []
  if not s or not t: c['empty']+=1;continue
  if len(s)==1 and len(t)==1:
   e=polib.POEntry(msgctxt=f.stem+':'+str(x['id']),msgid=s[0],msgstr=t[0])
  else:
   e=polib.POEntry(msgctxt=f.stem+':'+str(x['id']),msgid=s[0],msgid_plural=s[-1],msgstr_plural={i:v for i,v in enumerate(t)})
  po.append(e);texts.extend(t)
  if s==t:c['unchanged']+=1
  if len(t)>1 and len(set(t))==1:c['identical_plural_targets']+=1
  if collections.Counter(rx.findall(s[0]))!=collections.Counter(rx.findall(t[0])):c['token_review']+=1
  c['units']+=1
 summary[f.stem]=dict(c)
po.save(str(o/'checks.po'));(o/'text.txt').write_text('\n'.join(texts))
cmds={'msgfmt':['msgfmt','--check','-o','/dev/null',str(o/'checks.po')],
'lint':['/usr/bin/python3',str(root/'l10n-lint/l10n_lint.py'),'--no-terminology','--format','json',str(o/'checks.po')],
'hunspell':['hunspell','-p','/dev/null','-d',str(root/'hunspell-sv/sv_SE'),'-l',str(o/'text.txt')],
'svlang':['svlang','--json','skrivregler','--file',str(o/'text.txt')],
'svengelska':['svlang','--json','svengelska','--file',str(o/'text.txt')]}
res={}
for k,cmd in cmds.items():
 r=subprocess.run(cmd,capture_output=True,timeout=240);(o/(k+'.out')).write_bytes(r.stdout);(o/(k+'.err')).write_bytes(r.stderr);res[k]=r.returncode
tm=json.loads((b/'tm-all-consensus.json').read_text())
(o/'tm-hits.json').write_text(json.dumps([{'context':e.msgctxt,'source':e.msgid,'target':e.msgstr or e.msgstr_plural,'memory':tm[e.msgid]['sv']} for e in po if e.msgid in tm],ensure_ascii=False,indent=2))
with (root/'swedish-foss-terminology/termbank-flat.csv').open() as f:
 terms={r['source'].casefold():r['canonical'] for r in csv.DictReader(f) if r.get('source') and r.get('canonical')}
(o/'terms.json').write_text(json.dumps([{'source':e.msgid,'canonical':terms[e.msgid.casefold()]} for e in po if e.msgid.casefold() in terms],ensure_ascii=False,indent=2))
(o/'summary.json').write_text(json.dumps({'components':summary,'exit_codes':res},ensure_ascii=False,indent=2)+'\n')
print(len(po),res)
