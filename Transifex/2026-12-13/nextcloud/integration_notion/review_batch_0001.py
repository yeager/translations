import json,re,urllib.request,time,urllib.error
from pathlib import Path
b=Path(__file__).parent;live=json.loads((b/'integration_notion-live.json').read_text())['rows']
def open_retry(req,timeout=120):
 for attempt in range(5):
  try:return urllib.request.urlopen(req,timeout=timeout)
  except urllib.error.HTTPError as ex:
   if ex.code not in (429,500,502,503,504) or attempt==4:raise
   time.sleep(min(2**attempt,8))

fix={1:'Det gick inte att hämta OAuth-åtkomsttoken. ',2:'Fel vid OAuth-utbytena',15:'Notion-integrering',17:'Notions administrationsinställningar har sparats',18:'Det gick inte att spara Notions administrationsinställningar',19:'Om du vill tillåta att användarna i Nextcloud ansluter till Notion via OAuth skapar du en applikation i Notion och anger dess ID och hemlighet här.',21:'Se till att ange ”Redirect URI” så här',22:'Ange ”Application ID” och ”Application secret” nedan. Användarna i Nextcloud ser då knappen ”Anslut till Notion” i sina personliga inställningar.',28:'Anslutningen till Notion lyckades!',30:'Du har kopplats från',31:'Notion-inställningarna har sparats',32:'Det gick inte att spara Notion-inställningarna',39:'Varning: allt du skriver i sökfältet skickas till Notion i en begäran.',47:'Det gick inte att spara OAuth-tillståndet för Notion',49:'Du kan ändra inställningarna för Notion-integreringen under ”Anslutna konton” i dina personliga inställningar.'}
why={i:'Rättade formulering, terminologi eller interpunktion efter jämförelse med källan.' for i in fix}
def ph(s):return sorted(re.findall(r'\{[^{}]+\}|%(?:\d+\$)?[sdif]|%n',s))
rows=[]
for i,r in enumerate(live,1):
 src=r['source'];before=r['target'];after=dict(before)
 if i in fix:after['other']=fix[i]
 for form,s in src.items():assert ph(s)==ph(after.get(form,'')),(i,ph(s),ph(after.get(form,'')))
 assert all(src[f].count('\n')==after[f].count('\n') for f in src),i
 rows.append({**r,'position':i,'target_before':before,'target_after':after,'decision':'change' if before!=after else 'keep','reason':why.get(i,'Radgranskad mot källtext och sammanhang; den befintliga översättningen behålls.')})
(b/'integration_notion-batch-0001-reviewed.json').write_text(json.dumps({'project':'Nextcloud','resource':'integration_notion','date':'2026-12-13','batch':'1-52','row_count':len(rows),'rows':rows},ensure_ascii=False,indent=2)+'\n')
def q(s):return '"'+s.replace('\\','\\\\').replace('"','\\"').replace('\n','\\n').replace('\t','\\t')+'"'
lines=['msgid ""','msgstr ""','"Project-Id-Version: Nextcloud Notion Integration\\n"','"Language: sv\\n"','"Plural-Forms: nplurals=2; plural=(n != 1);\\n"','"PO-Revision-Date: 2026-12-13 00:00+0000\\n"','"Last-Translator: Swedish review\\n"','"Language-Team: Swedish\\n"','"MIME-Version: 1.0\\n"','"Content-Type: text/plain; charset=UTF-8\\n"','"Content-Transfer-Encoding: 8bit\\n"','']
for r in rows:
 for form,s in r['source'].items():lines += [f"#: {r['source_id']}",f"msgctxt {q(r['source_id']+':'+form)}",f"msgid {q(s)}",f"msgstr {q(r['target_after'][form])}",'']
(b/'integration_notion-batch-0001.sv.po').write_text('\n'.join(lines))
E={}
for line in Path.home().joinpath('.config/l10n/transifex.env').read_text().splitlines():
 if '=' in line and not line.startswith('#'):k,v=line.split('=',1);E[k]=v.strip().strip('"').strip("'")
t=E['TRANSIFEX_TOKEN'];base='https://rest.api.transifex.com/resource_translations/';H={'Authorization':'Bearer '+t,'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json'};verified=[]
for r in rows:
 if r['decision']!='change':continue
 u=base+r['translation_id']
 with open_retry(urllib.request.Request(u,headers={'Authorization':'Bearer '+t,'Accept':'application/vnd.api+json'}),timeout=120) as z:current=json.load(z)['data']['attributes'].get('strings')or{}
 if current not in (r['target_before'],r['target_after']):raise RuntimeError(('concurrent edit',r['position']))
 if current!=r['target_after']:
  body=json.dumps({'data':{'type':'resource_translations','id':r['translation_id'],'attributes':{'strings':r['target_after']}}},ensure_ascii=False).encode()
  with open_retry(urllib.request.Request(u,data=body,headers=H,method='PATCH'),timeout=120) as z:z.read()
 with open_retry(urllib.request.Request(u,headers={'Authorization':'Bearer '+t,'Accept':'application/vnd.api+json'}),timeout=120) as z:item=json.load(z)['data']
 if item['attributes'].get('strings')!=r['target_after']:raise RuntimeError(('readback mismatch',r['position']))
 verified.append(r['position'])
print(json.dumps({'reviewed_rows':len(rows),'changed_rows':sum(r['decision']=='change' for r in rows),'sent_and_readback_verified':verified},ensure_ascii=False))
