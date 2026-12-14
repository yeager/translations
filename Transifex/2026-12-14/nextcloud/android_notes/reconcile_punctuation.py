import json,pathlib,re,time,urllib.request
OUT=pathlib.Path(__file__).parent;BASE='https://rest.api.transifex.com';TOKEN=next(line.split('=',1)[1].strip().strip('"\'') for line in pathlib.Path('/home/yeager/.config/l10n/transifex.env').read_text().splitlines() if line.startswith('TRANSIFEX_TOKEN='));H={'Authorization':'Bearer '+TOKEN,'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json'}
def req(url,data=None,method=None):
 q=urllib.request.Request(url,data=data,headers=H,method=method)
 with urllib.request.urlopen(q,timeout=60) as r:return json.load(r)
d=json.loads((OUT/'android-notes-final.json').read_text());adj=[];locked=[]
for row in d['rows']:
 srcs=row['source']; targets=row['target']; new=dict(targets)
 if row.get('reviewed'):
  continue
 for form,source in srcs.items():
  target=new.get(form,''); original=target; s=source.rstrip(); t=target.rstrip()
  if not s: continue
  send=s[-1]
  if send in '.!?…':
   t=re.sub(r'[.!?…]+$','',t)
   t+=send
  else:
   t=re.sub(r'[.!?…]+$','',t)
  if row['key']=='error_dialog_tip_clear_storage':
   t='Du kan tömma lagringen genom att öppna appinformationen och välja Lagring → Rensa lagring. ⚠️ Varning: Då tas osynkroniserade anteckningar bort!'
  if row['key']=='error_dialog_tip_token_mismatch_clear_storage':
   t='Om problemet kvarstår kan du försöka lösa det genom att tömma lagringen för båda apparna: Nextcloud och Anteckningar.'
  if t!=original: new[form]=t
 if new!=targets: adj.append({'row':row,'before':targets,'after':new})
for item in adj:
 row=item['row'];tid=row['translation_id'];current=req(BASE+'/resource_translations/'+tid)['data']['attributes']
 if (current.get('strings') or {})!=item['before']: raise RuntimeError('prewrite mismatch: '+row['source_id'])
 if current.get('reviewed')!=row['reviewed'] or current.get('proofread')!=row['proofread']:raise RuntimeError('flag mismatch before '+row['source_id'])
 body={'data':{'type':'resource_translations','id':tid,'attributes':{'strings':item['after']}}}
 req(BASE+'/resource_translations/'+tid,json.dumps(body,ensure_ascii=False).encode(),'PATCH')
 current=req(BASE+'/resource_translations/'+tid)['data']['attributes']
 if (current.get('strings') or {})!=item['after']:raise RuntimeError('readback mismatch: '+row['source_id'])
 if current.get('reviewed')!=row['reviewed'] or current.get('proofread')!=row['proofread']:raise RuntimeError('flag mismatch after '+row['source_id'])
 row['target']=item['after']
for row in d['rows']:
 if row['reviewed']!=row.get('reviewed') or row['proofread']!=row.get('proofread'):raise RuntimeError('flag mismatch')
(OUT/'punctuation-adjustments.json').write_text(json.dumps({'adjusted_rows':len(adj),'keys':[x['row']['key'] for x in adj]},ensure_ascii=False,indent=2)+'\n')
(OUT/'android-notes-final.json').write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'punctuation_adjustments':len(adj),'keys':[x['row']['key'] for x in adj]},ensure_ascii=False))
