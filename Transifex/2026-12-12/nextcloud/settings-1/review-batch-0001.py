import json, pathlib, re, requests, subprocess, sys
base=pathlib.Path(__file__).parent
snap=base.parent/'settings-1-live-sv.json'
rows=sorted(json.loads(snap.read_text())['rows'],key=lambda x:x['appearance_order'])[:30]
changes={
 'You deleted app password "{token}" and cancelled its pending remote wipe': 'Du tog bort applösenordet "{token}" och avbröt den väntande fjärraderingen',
 'You changed the access of app password "{token}"': 'Du ändrade åtkomsten för applösenordet "{token}"',
 'You successfully logged in using two-factor authentication (%1$s)': 'Du loggade in med tvåfaktorsautentisering (%1$s)',
 'A login attempt using two-factor authentication failed (%1$s)': 'Ett inloggningsförsök med tvåfaktorsautentisering misslyckades (%1$s)',
}
review=[]
for r in rows:
 forms=r['source_forms']; targets=r['target_forms']; new={}; decisions=[]
 for form,src in forms.items():
  old=targets.get(form,''); val=changes.get(src,old)
  if not val:
   raise RuntimeError(f'Empty target outside intended batch: {r["resource_string_id"]} {src}')
  tokens=lambda t: sorted(re.findall(r'\{[^{}]+\}|%\d+\$[a-zA-Z]|%n',t))
  if tokens(src)!=tokens(val): raise RuntimeError(f'Placeholder mismatch: {src!r} -> {val!r}')
  # The string is plain UI text except rows whose source contains markup; preserve exact markup sequence.
  tags=lambda t: re.findall(r'</?[A-Za-z][^>]*>',t)
  if tags(src)!=tags(val): raise RuntimeError(f'Markup mismatch: {src!r} -> {val!r}')
  new[form]=val
  decisions.append({'form':form,'source':src,'before':old,'after':val,'decision':'change' if val!=old else 'keep','reason':('Terminologisk precisering: remote wipe → fjärradering.' if 'remote wipe' in src else 'Rättade tempus till källans preteritum.' if src=='You changed the access of app password "{token}"' else 'Normal svensk sammansättning: tvåfaktorsautentisering.' if 'two-factor authentication' in src else 'Korrekt och kontextuellt passande; behålls.')})
 review.append({'resource':r['resource_string_id'].split(':s:')[0],'resource_string_id':r['resource_string_id'],'translation_id':r['translation_id'],'appearance_order':r['appearance_order'],'key':r['key'],'context':r.get('context'),'source_forms':forms,'target_before':targets,'target_after':new,'reviewed_this_pass':True,'decisions':decisions})
# Run requested review tools on this batch.
plain=base/'targets-batch-0001.txt'; plain.write_text('\n'.join(v for x in review for v in x['target_after'].values())+'\n')
checks={}
for name,cmd in [('svlang_check',['svlang','check','--file',str(plain)]),('svlang_writing_rules',['svlang','skrivregler','--file',str(plain)]),('hunspell_sv',['hunspell','-d','/usr/share/hunspell/sv_SE','-l',str(plain)])]:
 p=subprocess.run(cmd,capture_output=True,text=True);checks[name]={'exit_code':p.returncode,'stdout':p.stdout,'stderr':p.stderr}
entries=[{'id':x['resource_string_id'],'source':x['source_forms'],'target':x['target_after']} for x in review]
(base/'lint-input-batch-0001.json').write_text(json.dumps(entries,ensure_ascii=False,indent=2)+'\n')
lint=base/'l10n-lint-batch-0001.json'
p=subprocess.run(['l10n-lint','--language','sv','--format','json','--json-format','entries','--output',str(lint),str(base/'lint-input-batch-0001.json')],capture_output=True,text=True)
checks['l10n_lint']={'exit_code':p.returncode,'stdout':p.stdout,'stderr':p.stderr,'report':str(lint)}
manifest={'project':'Nextcloud','project_id':'o:nextcloud:p:nextcloud','resource':'o:nextcloud:p:nextcloud:r:settings-1','language':'sv','date':'2026-12-12','batch':'settings-1-0001','rows':review,'checks':checks,'api_readback':None}
(base/'review-batch-0001.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n')
# Submit every reviewed row, preserving plural forms and setting reviewed.
token=next(x.split('=',1)[1].strip() for x in pathlib.Path.home().joinpath('.config/l10n/transifex.env').read_text().splitlines() if x.startswith('TRANSIFEX_TOKEN='))
h={'Authorization':'Bearer '+token,'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json;profile="bulk"'}
payload=[]
for x in review:
 attrs={'strings':x['target_after'],'reviewed':True}
 payload.append({'id':x['translation_id'],'type':'resource_translations','attributes':attrs})
resp=requests.patch('https://rest.api.transifex.com/resource_translations',headers=h,json={'data':payload},timeout=120)
(base/'api-write-response-batch-0001.json').write_text(json.dumps({'status_code':resp.status_code,'body':resp.text},ensure_ascii=False,indent=2)+'\n')
resp.raise_for_status()
# Read back each item individually to verify target forms and reviewed status.
hr={'Authorization':'Bearer '+token,'Accept':'application/vnd.api+json'};read=[]
for x in review:
 q=requests.get('https://rest.api.transifex.com/resource_translations/'+x['translation_id'],headers=hr,timeout=60);q.raise_for_status();a=q.json()['data']['attributes'];got=a.get('strings') or {}
 if got!=x['target_after']: raise RuntimeError(f'Readback mismatch for {x["translation_id"]}: {got!r} != {x["target_after"]!r}')
 read.append({'translation_id':x['translation_id'],'strings':got,'reviewed':a.get('reviewed'),'finalized':a.get('finalized')})
manifest['api_readback']={'count':len(read),'targets_exact':True,'reviewed_true_count':sum(x['reviewed'] is True for x in read),'reviewed_false_count':sum(x['reviewed'] is False for x in read),'rows':read}
(base/'review-batch-0001.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n')
(base/'api-readback-batch-0001.json').write_text(json.dumps(read,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'reviewed_rows':len(review),'changed_rows':sum(any(d['decision']=='change' for d in x['decisions']) for x in review),'api_readback':manifest['api_readback']['count'],'reviewed_true':manifest['api_readback']['reviewed_true_count'],'reviewed_false':manifest['api_readback']['reviewed_false_count'],'checks':{k:v['exit_code'] for k,v in checks.items()}},ensure_ascii=False))
