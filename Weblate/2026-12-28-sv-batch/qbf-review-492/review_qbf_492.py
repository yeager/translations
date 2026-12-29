import json, time, subprocess, pathlib, requests, polib
from auth import token
b=pathlib.Path(__file__).parent
out=b/'qbf-review-492';out.mkdir(exist_ok=True)
x=next(x for x in json.loads((b/'failing-units-485.json').read_text())['abstract-play/gameslib'] if x['context']=='notes.qbf')
s=requests.Session();s.headers['Authorization']='Token '+token()
def request(method,url,**kw):
 for i in range(5):
  r=s.request(method,url,timeout=60,**kw)
  if r.status_code!=429:
   r.raise_for_status();time.sleep(3);return r
  delay=int(r.headers.get('Retry-After','60'))
  if delay>180:raise RuntimeError('Rate limited')
  time.sleep(delay+2)
 raise RuntimeError('Rate limited')
j=request('GET',x['url']).json()
assert j['source']==x['source'] and j['target']==x['target'] and j['context']=='notes.qbf'
old=j['target'][0]
assert old.count('pieregeln')==1 and 'pie rule' in j['source'][0]
new=old.replace('pieregeln','bytesregeln (pie rule)')
po=polib.POFile();po.metadata={'Project-Id-Version':'Abstract Play','Language':'sv','Content-Type':'text/plain; charset=UTF-8','Plural-Forms':'nplurals=2; plural=(n != 1);'}
po.append(polib.POEntry(msgctxt=j['context'],msgid=j['source'][0],msgstr=new));po.save(str(out/'delta.po'))
(out/'text.txt').write_text(new)
root=pathlib.Path('/tmp/sv-review-tools-471')
commands={
 'msgfmt':['msgfmt','--check','-o','/dev/null',str(out/'delta.po')],
 'lint':['/usr/bin/python3',str(root/'l10n-lint/l10n_lint.py'),'--no-terminology','--format','json',str(out/'delta.po')],
 'hunspell':['hunspell','-p','/dev/null','-d',str(root/'hunspell-sv/sv_SE'),'-l',str(out/'text.txt')],
 'svlang':['svlang','--json','skrivregler','--file',str(out/'text.txt')],
 'svengelska':['svlang','--json','svengelska','--file',str(out/'text.txt')]}
checks={}
for name,cmd in commands.items():
 p=subprocess.run(cmd,capture_output=True,timeout=120)
 (out/(name+'.out')).write_bytes(p.stdout);(out/(name+'.err')).write_bytes(p.stderr)
 checks[name]=p.returncode
assert checks['msgfmt']==0
# Context and source were checked above. Update the single reviewed unit.
request('PATCH',x['url'],json={'target':[new],'state':20})
read=request('GET',x['url']).json()
record={'url':x['url'],'context':j['context'],'source':j['source'],'before':old,'after':new,'readback':read['target'],'verified':read['target']==[new],'checks':checks,'reason':'Pie rule means bytesregeln, allowing players to exchange sides.'}
(out/'result.json').write_text(json.dumps(record,ensure_ascii=False,indent=2))
assert record['verified']
print('QBF correction verified',checks)
