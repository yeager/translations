import json,subprocess,polib,pathlib,re,collections
P=pathlib.Path
en=json.loads(subprocess.check_output(['git','-C','/tmp/pokemon-context-review-406','show','HEAD:assets/i18n/en.json']))
old={e.msgctxt:(e.msgid,e.msgstr) for e in polib.pofile('pokemon-studio-reviewed.po')}
fix=dict(l.split('|',1) for l in P('pokemon-current-410.tsv').read_text().splitlines())
missing=set(en)-set(old)
changed={k for k in set(en)&set(old) if en[k]!=old[k][0]}
assert set(fix)==missing|changed,(sorted((missing|changed)-set(fix)),sorted(set(fix)-(missing|changed)))
rx=re.compile(r'\$?\{\{[^{}]+\}\}|\$\{[^{}]+\}|%\d*\$?[sd]')
out={}
for k,s in en.items():
 v=fix[k] if k in fix else old[k][1]
 assert collections.Counter(rx.findall(s))==collections.Counter(rx.findall(v)),k
 out[k]=v
P('pokemon-studio-current-410.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
print('Aktuella nycklar',len(out),'nya',len(missing),'ändrade',len(changed),'borttagna',len(set(old)-set(en)))
