import pathlib,subprocess,json,csv,polib
b=pathlib.Path(__file__).parent;o=b/'quizdock-501';root=pathlib.Path('/tmp/sv-review-tools-471')
cmds={'msgfmt':['msgfmt','--check','-o','/dev/null',str(o/'qa.po')],
'lint':['/usr/bin/python3',str(root/'l10n-lint/l10n_lint.py'),'--no-terminology','--format','json',str(o/'qa.po')],
'hunspell':['hunspell','-p','/dev/null','-d',str(root/'hunspell-sv/sv_SE'),'-l',str(o/'text.txt')],
'svlang':['svlang','--json','skrivregler','--file',str(o/'text.txt')],
'svengelska':['svlang','--json','svengelska','--file',str(o/'text.txt')]}
res={}
for k,cmd in cmds.items():
 r=subprocess.run(cmd,capture_output=True,timeout=240);(o/(k+'.out')).write_bytes(r.stdout);(o/(k+'.err')).write_bytes(r.stderr);res[k]=r.returncode
tm=json.loads((b/'tm-all-consensus.json').read_text());po=polib.pofile(str(o/'qa.po'))
(o/'tm-hits.json').write_text(json.dumps([{'context':e.msgctxt,'source':e.msgid,'target':e.msgstr,'memory':tm[e.msgid]['sv']} for e in po if e.msgid in tm],ensure_ascii=False,indent=2))
with (root/'swedish-foss-terminology/termbank-flat.csv').open() as f:
 terms={r['source'].casefold():r['canonical'] for r in csv.DictReader(f) if r.get('source') and r.get('canonical')}
(o/'terms.json').write_text(json.dumps([{'source':e.msgid,'target':e.msgstr,'canonical':terms[e.msgid.casefold()]} for e in po if e.msgid.casefold() in terms],ensure_ascii=False,indent=2))
(o/'qa.json').write_text(json.dumps({'entries':len(po),'exit_codes':res},indent=2))
print((o/'qa.json').read_text())
