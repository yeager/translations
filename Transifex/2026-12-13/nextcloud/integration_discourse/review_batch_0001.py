import json,re,urllib.request
from pathlib import Path
b=Path(__file__).parent;live=json.loads((b/'integration_discourse-live.json').read_text())['rows']
fix={
2:'Fel vid autentiseringsutbytet',
14:'Integrering med Discourse, ett system för forum och hantering av sändlistor',
15:'Discourse-integreringen lägger till en widget på instrumentpanelen som visar viktiga aviseringar\noch gör det möjligt att hitta ämnen och inlägg med Nextclouds enhetliga sökning.',
20:'URL:en till Discourse är ogiltig',
29:'Registrera protokollhanteraren',
30:'I Chrome/Chromium bör ett popupfönster visas längst upp till vänster i webbläsaren där du kan tillåta sidan att öppna länkar av typen ”web+nextclouddiscourse”.',
31:'Om popupfönstret inte visas kan du ändå klicka på ikonen i adressfältet.',
33:'Om du fortfarande inte lyckas registrera protokollet kontrollerar du inställningarna på den här sidan:',
36:'Discourse-instansens adress'}
why={2:'Ersatte det engelsknära ”under” med idiomatisk svensk preposition.',14:'Gjorde systembeskrivningen tydligare och använde etablerad svensk term för mailing list.',15:'Rättade konstruktionen ”tillhandahåller en widget” och gjorde meningen fullständig och naturlig.',20:'Ersatte den oidiomatiska sammansättningen ”Discourse-URL:en”.',29:'Använde bestämd form för den befintliga protokollhanteraren.',30:'Använde svensk stavning för popupfönster och rättade ordföljden.',31:'Använde svensk term för popupfönster och gjorde hänvisningen idiomatisk.',33:'Ersatte det engelsknära ”denna sida” med idiomatisk svenska.',36:'Gjorde rubriken kort och naturlig på svenska.'}
def ph(s):return sorted(re.findall(r'\{[^{}]+\}|%(?:\d+\$)?[sdif]|%n',s))
rows=[]
for i,r in enumerate(live,1):
 src=r['source'];before=r['target'];after=dict(before)
 if i in fix:assert set(src)==set(before)=={'other'};after['other']=fix[i]
 for form,s in src.items():assert ph(s)==ph(after.get(form,'')),(i,form,ph(s),ph(after.get(form,'')))
 assert all(src[f].count('\n')==after[f].count('\n') for f in src),i
 rows.append({**r,'position':i,'target_before':before,'target_after':after,'decision':'change' if before!=after else 'keep','reason':why.get(i,'Radgranskad mot källtext och sammanhang; den befintliga översättningen behålls.')})
(b/'integration_discourse-batch-0001-reviewed.json').write_text(json.dumps({'project':'Nextcloud','resource':'integration_discourse','date':'2026-12-13','batch':'1-48','row_count':len(rows),'rows':rows},ensure_ascii=False,indent=2)+'\n')
def q(s):return '"'+s.replace('\\','\\\\').replace('"','\\"').replace('\n','\\n').replace('\t','\\t')+'"'
lines=['msgid ""','msgstr ""','"Project-Id-Version: Nextcloud Discourse Integration\\n"','"Language: sv\\n"','"Plural-Forms: nplurals=2; plural=(n != 1);\\n"','"PO-Revision-Date: 2026-12-13 00:00+0000\\n"','"Last-Translator: Swedish review\\n"','"Language-Team: Swedish\\n"','"MIME-Version: 1.0\\n"','"Content-Type: text/plain; charset=UTF-8\\n"','"Content-Transfer-Encoding: 8bit\\n"','']
for r in rows:
 for form,s in r['source'].items():lines += [f"#: {r['source_id']}",f"msgctxt {q(form)}",f"msgid {q(s)}",f"msgstr {q(r['target_after'][form])}",'']
(b/'integration_discourse-batch-0001.sv.po').write_text('\n'.join(lines))
E={}
for line in Path.home().joinpath('.config/l10n/transifex.env').read_text().splitlines():
 if '=' in line and not line.startswith('#'):k,v=line.split('=',1);E[k]=v.strip().strip('"').strip("'")
t=E['TRANSIFEX_TOKEN'];base='https://rest.api.transifex.com/resource_translations/';H={'Authorization':'Bearer '+t,'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json'};verified=[]
for r in rows:
 if r['decision']!='change':continue
 u=base+r['translation_id']
 with urllib.request.urlopen(urllib.request.Request(u,headers={'Authorization':'Bearer '+t,'Accept':'application/vnd.api+json'}),timeout=120) as z:current=json.load(z)['data']['attributes'].get('strings')or{}
 if current not in (r['target_before'],r['target_after']):raise RuntimeError(('concurrent edit',r['position']))
 if current!=r['target_after']:
  body=json.dumps({'data':{'type':'resource_translations','id':r['translation_id'],'attributes':{'strings':r['target_after']}}},ensure_ascii=False).encode()
  with urllib.request.urlopen(urllib.request.Request(u,data=body,headers=H,method='PATCH'),timeout=120) as z:z.read()
 with urllib.request.urlopen(urllib.request.Request(u,headers={'Authorization':'Bearer '+t,'Accept':'application/vnd.api+json'}),timeout=120) as z:item=json.load(z)['data']
 if item['attributes'].get('strings')!=r['target_after']:raise RuntimeError(('readback mismatch',r['position']))
 verified.append(r['position'])
print(json.dumps({'reviewed_rows':len(rows),'changed_rows':sum(r['decision']=='change' for r in rows),'sent_and_readback_verified':verified},ensure_ascii=False))
