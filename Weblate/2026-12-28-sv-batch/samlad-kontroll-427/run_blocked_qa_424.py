import pathlib,subprocess,json,collections,polib
P=pathlib.Path;root=P('blocked-qa-424');report={};combined=polib.POFile()
combined.metadata={'Language':'sv','Content-Type':'text/plain; charset=UTF-8','Plural-Forms':'nplurals=2; plural=(n != 1);'}
for f in sorted(root.glob('*--*.po')):
 name=f.stem;d=root/name;d.mkdir(exist_ok=True)
 p=polib.pofile(str(f))
 for e in p:
  combined.append(polib.POEntry(msgctxt=name+':'+(e.msgctxt or ''),msgid=e.msgid,msgid_plural=e.msgid_plural,msgstr=e.msgstr,msgstr_plural=dict(e.msgstr_plural)))
 def run(cmd,out):
  r=subprocess.run(cmd,stdout=subprocess.PIPE,stderr=subprocess.PIPE,text=True)
  (d/out).write_text(r.stdout);return r
 m=run(['msgfmt','--check','-o','/dev/null',str(f)],'msgfmt.stdout');(d/'msgfmt.stderr').write_text(m.stderr)
 v=run(['svlang','--json','check','--file',str(f)],'svlang.json')
 l=run(['l10n-lint',str(f),'--format','json'],'lint.json')
 lint=json.loads(l.stdout);rules=collections.Counter((x['severity'],x['rule']) for x in lint['issues'])
 text='\n'.join(t for e in p for t in (list(e.msgstr_plural.values()) if e.msgid_plural else [e.msgstr]))
 h=subprocess.run(['hunspell','-d','sv_SE','-l'],input=text,stdout=subprocess.PIPE,stderr=subprocess.PIPE,text=True)
 (d/'hunspell.txt').write_text('\n'.join(sorted(h.stdout.splitlines()))+'\n')
 report[name]={'entries':len(p),'msgfmt_exit':m.returncode,'svlang_exit':v.returncode,'lint_errors':lint['errors'],'lint_warnings':lint['warnings'],'rules':{a+':'+b:n for (a,b),n in rules.items()},'hunspell_tokens':len(h.stdout.splitlines()),'hunspell_exit':h.returncode}
 print(name,report[name]['entries'],'lint',lint['errors'],lint['warnings'],flush=True)
combined.save(str(root/'combined-qa.po'))
(root/'report.json').write_text(json.dumps(report,ensure_ascii=False,indent=2))
