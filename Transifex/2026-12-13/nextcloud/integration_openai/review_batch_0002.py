import json,re,urllib.request,time,urllib.error
from pathlib import Path
b=Path(__file__).parent;live=json.loads((b/'integration_openai-live.json').read_text())['rows']
def open_retry(req,timeout=120):
 for attempt in range(5):
  try:return urllib.request.urlopen(req,timeout=timeout)
  except urllib.error.HTTPError as ex:
   if ex.code not in (429,500,502,503,504) or attempt==4:raise
   time.sleep(min(2**attempt,8))
fix={122:'Medel',124:'%s (instruktion förbättrad av en språkmodell)',125:'Förbättrade instruktioner',126:'Instruktionerna efter förbättring med språkmodellen, en per genererad bild, så som de skickas till bildmodellen.',129:'Det går inte att generera färre än en bild',133:'Integrering med OpenAI- och LocalAI-tjänster',153:'Lagringsperiod för användningsdata (dagar)',164:{'one':'Kvoten beräknas över en rullande period på %n dag','other':'Kvoten beräknas över en rullande period på %n dagar'},174:'Basic Auth-användare',175:'Basic Auth-lösenord',183:{'one':'Kvoten tillämpas utifrån användningen under %n dag','other':'Kvoten tillämpas utifrån användningen under %n dagar'},184:{'one':'Kvoten återställs den {nth_day}:e varje månad','other':'Kvoten återställs den {nth_day}:e var %n:e månad'},185:'Tidpunkt då kvoten börjar tillämpas',214:'Storleken har ännu inte formatet {format}. Därför sparas den inte.'}
why={i:'Rättade terminologi eller formulering efter jämförelse med sammanhanget.' for i in fix}
def val(x,f):return x.get(f,'') if isinstance(x,dict) else x
def ph(s):return sorted(re.findall(r'\{[^{}]+\}|%(?:\d+\$)?[sdif]|%n',s))
rows=[]
for i,r in enumerate(live[110:220],111):
 src=r['source'];before=r['target'];after=dict(before)
 if i in fix:
  for form in src:after[form]=val(fix[i],form)
 if i==134:
  t=after['other'].replace('fri prompt','fri instruktion').replace('prompt som förbättrats av en språkmodell','instruktion som förbättrats av en språkmodell').replace('text till tal','text-till-tal')
  after['other']=t
  if t!=before['other']:why[i]='Ersatte prompt med instruktion och standardiserade text-till-tal; bevarade innehåll och formatering.'
 for form,s in src.items():assert ph(s)==ph(after.get(form,'')),(i,form,ph(s),ph(after.get(form,'')))
 assert all(before[f].count('\n')==after[f].count('\n') for f in src),i
 rows.append({**r,'position':i,'target_before':before,'target_after':after,'decision':'change' if before!=after else 'keep','reason':why.get(i,'Radgranskad mot källtext och sammanhang; den befintliga översättningen behålls.')})
(b/'integration_openai-batch-0002-reviewed.json').write_text(json.dumps({'project':'Nextcloud','resource':'integration_openai','date':'2026-12-13','batch':'111-220','row_count':len(rows),'rows':rows},ensure_ascii=False,indent=2)+'\n')
def q(s):return '"'+s.replace('\\','\\\\').replace('"','\\"').replace('\n','\\n').replace('\t','\\t')+'"'
lines=['msgid ""','msgstr ""','"Project-Id-Version: Nextcloud OpenAI Integration\\n"','"Language: sv\\n"','"Plural-Forms: nplurals=2; plural=(n != 1);\\n"','"PO-Revision-Date: 2026-12-13 00:00+0000\\n"','"Last-Translator: Swedish review\\n"','"Language-Team: Swedish\\n"','"MIME-Version: 1.0\\n"','"Content-Type: text/plain; charset=UTF-8\\n"','"Content-Transfer-Encoding: 8bit\\n"','']
for r in rows:
 for form,s in r['source'].items():lines += [f"#: {r['source_id']}",f"msgctxt {q(r['source_id']+':'+form)}",f"msgid {q(s)}",f"msgstr {q(r['target_after'][form])}",'']
(b/'integration_openai-batch-0002.sv.po').write_text('\n'.join(lines))
E={}
for line in Path.home().joinpath('.config/l10n/transifex.env').read_text().splitlines():
 if '=' in line and not line.startswith('#'):k,v=line.split('=',1);E[k]=v.strip().strip('"').strip("'")
t=E['TRANSIFEX_TOKEN'];base='https://rest.api.transifex.com/resource_translations/';H={'Authorization':'Bearer '+t,'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json'};verified=[]
for r in rows:
 if r['decision']!='change':continue
 u=base+r['translation_id']
 with open_retry(urllib.request.Request(u,headers={'Authorization':'Bearer '+t,'Accept':'application/vnd.api+json'})) as z:current=json.load(z)['data']['attributes'].get('strings')or{}
 if current not in (r['target_before'],r['target_after']):raise RuntimeError(('concurrent edit',r['position']))
 if current!=r['target_after']:
  body=json.dumps({'data':{'type':'resource_translations','id':r['translation_id'],'attributes':{'strings':r['target_after']}}},ensure_ascii=False).encode()
  with open_retry(urllib.request.Request(u,data=body,headers=H,method='PATCH')) as z:z.read()
 with open_retry(urllib.request.Request(u,headers={'Authorization':'Bearer '+t,'Accept':'application/vnd.api+json'})) as z:item=json.load(z)['data']
 if item['attributes'].get('strings')!=r['target_after']:raise RuntimeError(('readback mismatch',r['position']))
 verified.append(r['position'])
print(json.dumps({'reviewed_rows':len(rows),'changed_rows':sum(r['decision']=='change' for r in rows),'sent_and_readback_verified':verified},ensure_ascii=False))
