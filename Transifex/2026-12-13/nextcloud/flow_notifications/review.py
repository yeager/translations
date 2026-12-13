import json,re,urllib.request,urllib.error
from pathlib import Path
b=Path(__file__).parent;live=json.loads((b/'flow_notifications-live.json').read_text())['rows']
fix={6:'Välj en titel för aviseringen (valfritt)',7:'Aktivera möjligheten för användare att konfigurera aviseringar med anpassade villkor i sina Flow-konfigurationer.\n\nAnvändare kan konfigurera ett Flow-flöde av typen ”Skicka en avisering” i sina personliga inställningar. De kan välja vilka händelser som ska utlösa flödet och andra villkor, till exempel filtyper, tilldelade taggar, tidsintervall med mera. De kan ange en text som ger sammanhang när aviseringen visas.\n\nFör att använda appen `Flow-aviseringar` måste appen `Aviseringar` vara installerad och aktiverad. Appen `Aviseringar` tillhandahåller de API:er som krävs för att `Flow-aviseringar` ska fungera korrekt.\n\n![Konfiguration av aviseringsflöde](https://raw.githubusercontent.com/nextcloud/flow_notifications/master/screenshots/configuration.png)\n\nNär en händelse inträffar och alla villkor är uppfyllda får användaren en vanlig Nextcloud-avisering.\n\n![Flow-avisering](https://raw.githubusercontent.com/nextcloud/flow_notifications/master/screenshots/notification.png)'}
why={6:'Skriver om sammansättningen till en naturligare instruktion.',7:'Förenhetligar appnamnen med svensk titeltext och rättar hänvisningen till den lokaliserade appen Aviseringar; behåller produktnamnet Flow.'}
def ph(s):return sorted(re.findall(r'\{[^{}]+\}|%(?:\d+\$)?[sdif]|%n',s))
rows=[]
for i,r in enumerate(live,1):
 after=dict(r['target'])
 if i in fix:after['other']=fix[i]
 for form,s in r['source'].items():
  if ph(s)!=ph(after.get(form,'')):raise ValueError((i,form,'placeholder mismatch'))
 rows.append({**r,'position':i,'target_before':r['target'],'target_after':after,'decision':'change' if after!=r['target'] else 'keep','reason':why.get(i,'Radgranskad mot källtext, appkontext, terminologi, svenska, markeringar och URL:er; befintlig översättning behålls.')})
(b/'flow_notifications-reviewed.json').write_text(json.dumps({'project':'Nextcloud','resource':'flow_notifications','date':'2026-12-13','row_count':len(rows),'rows':rows},ensure_ascii=False,indent=2)+'\n')
def q(s):return '"'+s.replace('\\','\\\\').replace('"','\\"').replace('\n','\\n').replace('\t','\\t')+'"'
lines=['msgid ""','msgstr ""','"Project-Id-Version: Nextcloud Flow Notifications\\n"','"Language: sv\\n"','"Plural-Forms: nplurals=2; plural=(n != 1);\\n"','"PO-Revision-Date: 2026-12-13 00:00+0000\\n"','"Last-Translator: Swedish review\\n"','"Language-Team: Swedish\\n"','"MIME-Version: 1.0\\n"','"Content-Type: text/plain; charset=UTF-8\\n"','"Content-Transfer-Encoding: 8bit\\n"','']
for r in rows:
 for form,s in r['source'].items():lines += [f"#: {r['source_id']}",f"msgctxt {q(form)}",f"msgid {q(s)}",f"msgstr {q(r['target_after'][form])}",'']
(b/'nextcloud-flow-notifications-reviewed.sv.po').write_text('\n'.join(lines))
E={}
for line in Path.home().joinpath('.config/l10n/transifex.env').read_text().splitlines():
 if '=' in line and not line.startswith('#'):k,v=line.split('=',1);E[k]=v.strip().strip('"').strip("'")
t=E['TRANSIFEX_TOKEN'];base='https://rest.api.transifex.com/resource_translations/';H={'Authorization':'Bearer '+t,'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json'};writes=[];locked=[]
for r in rows:
 if r['decision']!='change':continue
 url=base+r['translation_id']
 with urllib.request.urlopen(urllib.request.Request(url,headers={'Authorization':'Bearer '+t,'Accept':'application/vnd.api+json'}),timeout=60) as z:cur=json.load(z)['data']['attributes'].get('strings')or{}
 if cur not in (r['target_before'],r['target_after']):raise RuntimeError(('concurrent change',r['position']))
 if cur!=r['target_after']:
  payload={'data':{'type':'resource_translations','id':r['translation_id'],'attributes':{'strings':r['target_after']}}}
  try:
   with urllib.request.urlopen(urllib.request.Request(url,data=json.dumps(payload,ensure_ascii=False).encode(),headers=H,method='PATCH'),timeout=60) as z:z.read()
  except urllib.error.HTTPError as ex:
   if ex.code==403:locked.append(r['position']);continue
   raise
 with urllib.request.urlopen(urllib.request.Request(url,headers={'Authorization':'Bearer '+t,'Accept':'application/vnd.api+json'}),timeout=60) as z:item=json.load(z)['data']
 if item['attributes'].get('strings')!=r['target_after']:raise RuntimeError(('readback',r['position']))
 writes.append(r['position'])
print(json.dumps({'rows':len(rows),'changes_proposed':len(fix),'sent_readback':writes,'locked':locked}))
