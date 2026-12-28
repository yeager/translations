import json,pathlib,subprocess,tempfile,shutil,csv
p=pathlib.Path(__file__).parent
rows=json.loads((p/'network-sign-in.json').read_text())
q=p/'qa';q.mkdir(exist_ok=True)
with tempfile.TemporaryDirectory() as t:
 t=pathlib.Path(t)
 for field,file in [('source','en.json'),('sv','sv.json')]:
  (t/file).write_text(json.dumps({k:v[field] for k,v in rows.items()},ensure_ascii=False,indent=2))
 (t/'sv.txt').write_text('\n'.join(v['sv'] for v in rows.values()))
 po='msgid ""\nmsgstr ""\n"Content-Type: text/plain; charset=UTF-8\\n"\n"Language: sv\\n"\n"Plural-Forms: nplurals=2; plural=(n != 1);\\n"\n\n'
 for k,v in rows.items():
  po+='msgctxt '+json.dumps(k)+'\nmsgid '+json.dumps(v['source'],ensure_ascii=False)+'\nmsgstr '+json.dumps(v['sv'],ensure_ascii=False)+'\n\n'
 (t/'sv.po').write_text(po)
 cmds={'lint':['l10n-lint',str(t/'sv.json'),'--reference',str(t/'en.json'),'--language','sv','--terminology','--glossary',str(p/'terminology.tsv'),'--format','json','--output',str(t/'lint.json')], 'msgfmt':['msgfmt','--check','-o','/dev/null',str(t/'sv.po')], 'consistency':['svlang','consistency',str(t/'sv.po')], 'svlang':['svlang','check','--file',str(t/'sv.txt')], 'hunspell':['hunspell','-d','sv_SE','-l']}
 status={}
 for name,cmd in cmds.items():
  r=subprocess.run(cmd,input=(t/'sv.txt').read_bytes() if name=='hunspell' else None,stdout=subprocess.PIPE,stderr=subprocess.STDOUT)
  status[name]=r.returncode
  (q/(name+'.txt')).write_bytes((t/'lint.json').read_bytes() if name=='lint' and (t/'lint.json').exists() else r.stdout.replace(str(t).encode(),b'<temporary>'))
 (q/'summary.json').write_text(json.dumps(status,indent=2)+'\n')
 print(status)
