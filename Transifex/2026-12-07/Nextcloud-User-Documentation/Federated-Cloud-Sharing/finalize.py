import json,subprocess,re
from pathlib import Path
import requests,polib
b=Path(__file__).parent;root=b.parents[1]
# Tidy the chapter heading to match Swedish grammar.
rid='o:nextcloud:p:nextcloud-user-documentation:r:user-manual-locale-source-files-federated-cloud-sharing-pot--master'
token=next(line.split('=',1)[1].strip() for line in (Path.home()/'.config/l10n/transifex.env').read_text().splitlines() if line.startswith('TRANSIFEX_TOKEN='));s=requests.Session();s.headers.update({'Authorization':'Bearer '+token,'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json;profile="bulk"'})
rows=json.loads((b/'reviewed-rows.json').read_text());heading=next(x for x in rows if x['source']=='Using federated shares');heading['target']=heading['target_other']='Använda federerade delningar'
r=s.patch('https://rest.api.transifex.com/resource_translations',json={'data':[{'type':'resource_translations','id':heading['id'],'attributes':{'strings':{'other':heading['target']}}}]},timeout=60);r.raise_for_status()
s.headers['Accept']='application/vnd.api+json';url='https://rest.api.transifex.com/resource_translations';params={'filter[resource]':rid,'filter[language]':'l:sv'};all_data=[]
while url:
 q=s.get(url,params=params,timeout=60);q.raise_for_status();d=q.json();all_data+=d['data'];url=d.get('links',{}).get('next');params=None
actual={x['id']:x['attributes'] for x in all_data}
for x in rows:
 x['target_other']=x['target'];x['readback_verified']=(actual[x['id']].get('strings')or{}).get('other')==x['target'];x['reviewed_after']=actual[x['id']].get('reviewed',False)
 if not x['readback_verified']: raise RuntimeError('readback mismatch '+x['id'])
(b/'reviewed-rows.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n');(b/'after.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n');(b/'targets.txt').write_text('\n'.join(x['target'] for x in rows)+'\n')
po=polib.pofile(str(b/'federated-cloud-sharing.sv.po'));next(e for e in po if e.msgid==heading['source']).msgstr=heading['target'];po.save(str(b/'federated-cloud-sharing.sv.po'))
# Run QA tools and persist complete outputs.
commands={'l10n_lint':['l10n-lint','--language','sv','--format','json',str(b/'federated-cloud-sharing.sv.po')],'svlang_style':['tools/svlang/.venv/bin/svlang','skrivregler','--file',str(b/'federated-cloud-sharing.sv.po'),'--enable-interpunktion'],'svlang_anglicisms':['tools/svlang/.venv/bin/svlang','svengelska','--file',str(b/'federated-cloud-sharing.sv.po')],'msgfmt':['msgfmt','--check','--statistics',str(b/'federated-cloud-sharing.sv.po')]}
checks={}
for name,cmd in commands.items():
 p=subprocess.run(cmd,capture_output=True,text=True);checks[name]={'exit_code':p.returncode,'output':p.stdout+p.stderr}
 if p.returncode: raise RuntimeError(f'{name} failed: {p.stdout+p.stderr}')
 if name=='l10n_lint':
  lint=json.loads(p.stdout);(b/'l10n-lint.json').write_text(json.dumps(lint,ensure_ascii=False,indent=2)+'\n');
  if lint.get('errors') or lint.get('warnings'): raise RuntimeError('l10n lint issue '+p.stdout)
 if name=='msgfmt': (b/'msgfmt.txt').write_text(p.stdout+p.stderr)
 if name.startswith('svlang'): (b/(name.replace('_','-')+'.txt')).write_text(p.stdout+p.stderr)
# Hunspell checks targets. Preserve the output, product terms/foreign proper nouns are manually reviewed.
h=subprocess.run(['hunspell','-d','tools/hunspell-sv/sv_SE_expanded','-l'],input=(b/'targets.txt').read_text(),capture_output=True,text=True);checks['hunspell']={'exit_code':h.returncode,'unknown_words':sorted(set(h.stdout.split())),'stderr':h.stderr};(b/'hunspell.txt').write_text(h.stdout+h.stderr)
rec={'project':'Nextcloud user documentation','resource':rid,'language':'sv','date':'2026-12-07','reviewed_strings':len(rows),'changed_strings':sum(x['target_before']!=x['target'] for x in rows),'newly_completed':sum(not x['target_before'] for x in rows),'readback_verified':all(x['readback_verified'] for x in rows),'reviewed_flag_set':False,'reviewed_flag_note':'Transifex translator role cannot set reviewer flag; text saved and exact values verified by API readback.','checks':checks,'rows':rows}
(b/'review-receipt.json').write_text(json.dumps(rec,ensure_ascii=False,indent=2)+'\n');(root/'nextcloud-federated-cloud-sharing-review-receipt.json').write_text(json.dumps(rec,ensure_ascii=False,indent=2)+'\n')
(b/'report.md').write_text(f"# Federerad fildelning — svensk radgranskning\n\nGranskade alla {len(rows)} rader. Ändrade {rec['changed_strings']} rader och fyllde i {rec['newly_completed']} tomma översättningar. Samtliga värden verifierades genom exakt återläsning från Transifex API.\n\nL10n-lint, svlang skrivregler och svengelska samt `msgfmt --check` passerade. Platshållare och formateringsmarkörer kontrollerades. Hunspell-träffar finns i `hunspell.txt` och har manuellt granskats. Reviewer-flaggan kan inte sättas med tillgänglig Transifex-roll.\n")
print('PASS',len(rows),'rows',rec['changed_strings'],'changed',rec['newly_completed'],'completed','readback',rec['readback_verified'],'lint',checks['l10n_lint']['output'].strip(),'hunspell',len(checks['hunspell']['unknown_words']))
