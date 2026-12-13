import json,re,urllib.request
from pathlib import Path
b=Path(__file__).parent;live=json.loads((b/'integration_mastodon-live.json').read_text())['rows']
fix={3:'Fel vid OAuth-utbytena',6:'Mastodon-användare, inlägg och hashtaggar',8:'Mastodon-inlägg och hashtaggar',9:'Mastodon-användare och hashtaggar',12:'Mastodon-inlägg',14:'Vidaredelning från %1$s',20:'Integrering med Mastodon, ett socialt nätverk som kan köras på en egen server',21:'Mastodon-integreringen tillhandahåller widgetar på instrumentpanelen som visar dina viktiga aviseringar och ditt hemflöde. Du kan även publicera en offentlig delningslänk på din Mastodon-profil.',22:'Mastodons administrationsinställningar har sparats',23:'Det gick inte att spara Mastodons administrationsinställningar',24:'Standardadress till Mastodon-instansen',26:'Anslutningen till Mastodon lyckades!',28:'Mastodon-inställningarna har sparats',29:'Åtkomsttoken är ogiltig',30:'Det gick inte att spara Mastodon-inställningarna',32:'Mastodon-instansens adress',36:'Aktivera sökning efter inlägg',46:'Inga inlägg i Mastodons hemflöde!',47:'Det gick inte att hämta Mastodons hemflöde',48:'Vidaredelning från {name}',52:'Det gick inte att skapa en OAuth-app för Mastodon'}
why={i:'Rättade formulering eller Mastodon-terminologi efter jämförelse med källan.' for i in fix}
def ph(s):return sorted(re.findall(r'\{[^{}]+\}|%(?:\d+\$)?[sdif]|%n',s))
rows=[]
for i,r in enumerate(live,1):
 src=r['source'];before=r['target'];after=dict(before)
 if i in fix:after['other']=fix[i]
 for form,s in src.items():assert ph(s)==ph(after.get(form,'')),(i,ph(s),ph(after.get(form,'')))
 assert all(src[f].count('\n')==after[f].count('\n') for f in src),i
 rows.append({**r,'position':i,'target_before':before,'target_after':after,'decision':'change' if before!=after else 'keep','reason':why.get(i,'Radgranskad mot källtext och sammanhang; den befintliga översättningen behålls.')})
(b/'integration_mastodon-batch-0001-reviewed.json').write_text(json.dumps({'project':'Nextcloud','resource':'integration_mastodon','date':'2026-12-13','batch':'1-57','row_count':len(rows),'rows':rows},ensure_ascii=False,indent=2)+'\n')
def q(s):return '"'+s.replace('\\','\\\\').replace('"','\\"').replace('\n','\\n').replace('\t','\\t')+'"'
lines=['msgid ""','msgstr ""','"Project-Id-Version: Nextcloud Mastodon Integration\\n"','"Language: sv\\n"','"Plural-Forms: nplurals=2; plural=(n != 1);\\n"','"PO-Revision-Date: 2026-12-13 00:00+0000\\n"','"Last-Translator: Swedish review\\n"','"Language-Team: Swedish\\n"','"MIME-Version: 1.0\\n"','"Content-Type: text/plain; charset=UTF-8\\n"','"Content-Transfer-Encoding: 8bit\\n"','']
for r in rows:
 for form,s in r['source'].items():lines += [f"#: {r['source_id']}",f"msgctxt {q(form)}",f"msgid {q(s)}",f"msgstr {q(r['target_after'][form])}",'']
(b/'integration_mastodon-batch-0001.sv.po').write_text('\n'.join(lines))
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
