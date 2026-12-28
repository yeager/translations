#!/usr/bin/env python3
"""Run the localization checks on a reviewed Peach JSON catalog."""
import collections,csv,gzip,json,pathlib,polib,re,subprocess,sys,tempfile
root=pathlib.Path(__file__).resolve().parent
name=sys.argv[1]
source=json.loads((root/'original'/name/'en.json').read_text())
target=json.loads((root/'reviewed'/(name+'.sv.json')).read_text())
qa=root/'qa';qa.mkdir(exist_ok=True)
def walk(a,b,key=''):
 if isinstance(a,dict):
  assert isinstance(b,dict) and a.keys()==b.keys(),key
  for k in a:yield from walk(a[k],b[k],key+'.'+k)
 else:
  assert isinstance(a,str) and isinstance(b,str),key
  yield key,a,b
rows=list(walk(source,target))
tokens=re.compile(r'\{\{[^}]*\}\}|\$\{[^}]*\}|</?[A-Za-z][^>\n]*>|%(?:\([^)]+\)|\d+\$)?[-+#0]*\d*(?:\.\d+)?[hlL]?[diouxXeEfFgGcrsa%]|`[^`]*`')
for k,a,b in rows:
 assert collections.Counter(tokens.findall(a))==collections.Counter(tokens.findall(b)),(k,a,b)
 assert a.count('\n')==b.count('\n'),k
 assert a.startswith(' ')==b.startswith(' ') and a.endswith(' ')==b.endswith(' '),k
with tempfile.TemporaryDirectory() as tmp:
 tmp=pathlib.Path(tmp)
 po=polib.POFile()
 po.metadata={'Project-Id-Version':'Peach '+name,'Language':'sv','Language-Team':'Swedish','PO-Revision-Date':'2026-12-28 00:00+0000','Last-Translator':'Swedish localization review','MIME-Version':'1.0','Content-Type':'text/plain; charset=UTF-8','Content-Transfer-Encoding':'8bit','Plural-Forms':'nplurals=2; plural=(n != 1);'}
 for k,a,b in rows:
  if a:po.append(polib.POEntry(msgctxt=k,msgid=a,msgstr=b))
 po.save(str(tmp/'check.po'))
 (tmp/'sv.txt').write_text('\n'.join(b for _,_,b in rows))
 cmds={
  'lint':['l10n-lint',str(root/'reviewed'/(name+'.sv.json')),'--reference',str(root/'original'/name/'en.json'),'--language','sv','--terminology','--glossary',str(root/'terminology.tsv'),'--format','json','--output',str(tmp/'lint.json')],
  'msgfmt':['msgfmt','--check','-o','/dev/null',str(tmp/'check.po')],
  'consistency':['svlang','consistency',str(tmp/'check.po')],
  'svlang':['svlang','check','--file',str(tmp/'sv.txt')],
  'hunspell':['hunspell','-d','sv_SE','-l']
 }
 status={}
 for label,cmd in cmds.items():
  r=subprocess.run(cmd,input=(tmp/'sv.txt').read_bytes() if label=='hunspell' else None,stdout=subprocess.PIPE,stderr=subprocess.STDOUT)
  status[label]=r.returncode
  data=(tmp/'lint.json').read_bytes() if label=='lint' and (tmp/'lint.json').exists() else r.stdout
  data=data.replace(str(tmp).encode(),b'<temporary>').replace(str(root).encode(),b'<project>')
  (qa/(name+'-manual.'+label+'.gz')).write_bytes(gzip.compress(data,mtime=0))
 (qa/(name+'-manual.summary.json')).write_text(json.dumps({'entries':len(rows),'exit_codes':status,'note':'svlang and hunspell may flag names, placeholders and code. Blank separators are intentional.'},indent=2)+'\n')
 print(name,len(rows),status)
