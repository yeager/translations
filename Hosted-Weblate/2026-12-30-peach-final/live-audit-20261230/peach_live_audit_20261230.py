from pathlib import Path
import json,re,collections,subprocess
import polib
base=Path(__file__).resolve().parent
out=base/'peach-live-audit-20261230';out.mkdir(exist_ok=True)
report={}
for c in ['server','dev']:
 a=json.loads(Path('/tmp/peach-'+c+'-live.json').read_text())
 po=polib.POFile();po.metadata={'Language':'sv','Content-Type':'text/plain; charset=UTF-8'}
 mismatch=[]
 for x in a:
  source=x['source'][0];target=x['target'][0]
  pattern=r'\{\{\s*([\w.]+)(?:[^{}]*?)\}\}'
  if collections.Counter(re.findall(pattern,source))!=collections.Counter(re.findall(pattern,target)):mismatch.append(x['id'])
  po.append(polib.POEntry(msgctxt=str(x['id']),msgid=source,msgstr=target))
 path=out/(c+'.po');po.save(str(path))
 textpath=out/(c+'.txt');textpath.write_text('\n'.join(x['target'][0] for x in a))
 results={}
 for name,cmd in {'msgfmt':['msgfmt','--check-format','-o','/dev/null',str(path)],'lint':['l10n-lint','--format','json',str(path)],'hunspell':['hunspell','-d','sv_SE','-l'],'svlang':['svlang','--json','check','--file',str(textpath)],'svengelska':['svlang','--json','svengelska','--file',str(textpath)]}.items():
  p=subprocess.run(cmd,input=textpath.read_text() if name=='hunspell' else None,text=True,capture_output=True,timeout=300)
  (out/(c+'-'+name+'.out')).write_text(p.stdout);(out/(c+'-'+name+'.err')).write_text(p.stderr)
  results[name]={'exit':p.returncode}
  if name=='lint':
   try:
    j=json.loads(p.stdout);results[name].update({k:j.get(k) for k in ['errors','warnings','entries_checked']})
   except ValueError: pass
  if name=='hunspell':results[name]['unknown_word_lines']=len(p.stdout.splitlines())
  if name in ['svlang','svengelska']:
   try:
    j=json.loads(p.stdout);results[name].update({k:len(j[k]) for k in ['naturalness_issues','anglicisms','writing_issues','hits'] if isinstance(j.get(k),list)})
   except ValueError:pass
 report[c]={'units':len(a),'empty':sum(not x['target'][0] for x in a),'fuzzy':sum(x['fuzzy'] for x in a),'weblate_failing_checks':sum(x['has_failing_check'] for x in a),'placeholder_mismatch_ids':mismatch,'tools':results}
(out/'report.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
print(json.dumps(report,ensure_ascii=False))
