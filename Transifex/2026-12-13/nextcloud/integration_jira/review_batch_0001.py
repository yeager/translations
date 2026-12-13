import json,re,urllib.request
from pathlib import Path
b=Path(__file__).parent;live=json.loads((b/'integration_jira-live.json').read_text())['rows']
fix={1:'Det gick inte att hämta listan över resurser som är tillgängliga via OAuth.',3:'Fel vid OAuth-utbytena',7:{'one':'Du har %n öppet ärende med ny aktivitet i Jira.','other':'Du har %n öppna ärenden med ny aktivitet i Jira.'},14:'Jira-integrering för användarstöd och ärendehantering',15:'Jira-integreringen tillhandahåller en widget på instrumentpanelen som visar dina viktigaste aviseringar,\nen gemensam sökfunktion för ärenden\noch aviseringar om ny aktivitet för ärenden som tilldelats dig.',16:'Jiras administrationsinställningar har sparats',17:'Det gick inte att spara Jiras administrationsinställningar',18:'Om du vill tillåta att användarna i Nextcloud autentiserar sig med OAuth mot Jira skapar du en applikation i Jiras administrationsinställningar och anger appens ID och hemlighet här.',20:'Se till att ange följande som omdirigerings-/återanropsadress',21:'Glöm inte att göra Jira OAuth-applikationen offentlig.',22:'Så gör du Jira OAuth-applikationen offentlig',23:'Ange ”Client ID” och ”Client secret” nedan. Användarna i Nextcloud ser då knappen ”Anslut till Jira” i sina personliga inställningar.',25:'ID för din applikation',27:'Applikationens hemlighet',28:'Begränsa URL:en till den lokalt installerade instansen',30:'Aktivera förhandsvisningar av länkar',31:'Ej tilldelat',36:'Tilldelad person',37:'Skapad',38:'Uppdaterad',40:'Det gick inte att hämta OAuth-åtkomsttoken:',41:'Jira-inställningarna har sparats',42:'Det gick inte att spara Jira-inställningarna',44:'Det går inte att ansluta till Jira-instansen',45:'Inloggningsuppgifterna är ogiltiga eller kontot är låst',47:'Det gick inte att spara Jiras OAuth-tillstånd',50:'Aktivera enhetlig sökning efter ärenden',51:'Aktivera länkförhandsvisningar för användare',52:'Aktivera aviseringar om öppna ärenden',53:'Varning: allt du skriver i sökfältet skickas till Jira.',54:'Välj Jira-projekt för widgeten på instrumentpanelen',56:'Endast projekt som är tillgängliga för ditt Jira-konto visas.',59:'Be Nextcloud-administratören konfigurera en OAuth-app för Jira Cloud så att du kan ansluta till tjänsten.',60:'Jira Software installerat på egen server',61:'Adress till den lokalt installerade Jira-instansen',67:'Anslut till den här Jira-instansen',70:'Det gick inte att nå Jira'}
why={i:'Rättade formulering, terminologi eller böjning efter jämförelse med källan.' for i in fix}
def val(x,f):return x.get(f,'') if isinstance(x,dict) else x
def ph(s):return sorted(re.findall(r'\{[^{}]+\}|%(?:\d+\$)?[sdif]|%n',s))
rows=[]
for i,r in enumerate(live,1):
 src=r['source'];before=r['target'];after=dict(before)
 if i in fix:
  for form in src:after[form]=val(fix[i],form)
 for form,s in src.items():assert ph(s)==ph(after.get(form,'')),(i,form,ph(s),ph(after.get(form,'')))
 assert all(src[f].count('\n')==after[f].count('\n') for f in src),i
 rows.append({**r,'position':i,'target_before':before,'target_after':after,'decision':'change' if before!=after else 'keep','reason':why.get(i,'Radgranskad mot källtext och sammanhang; den befintliga översättningen behålls.')})
(b/'integration_jira-batch-0001-reviewed.json').write_text(json.dumps({'project':'Nextcloud','resource':'integration_jira','date':'2026-12-13','batch':'1-73','row_count':len(rows),'rows':rows},ensure_ascii=False,indent=2)+'\n')
def q(s):return '"'+s.replace('\\','\\\\').replace('"','\\"').replace('\n','\\n').replace('\t','\\t')+'"'
lines=['msgid ""','msgstr ""','"Project-Id-Version: Nextcloud Jira Integration\\n"','"Language: sv\\n"','"Plural-Forms: nplurals=2; plural=(n != 1);\\n"','"PO-Revision-Date: 2026-12-13 00:00+0000\\n"','"Last-Translator: Swedish review\\n"','"Language-Team: Swedish\\n"','"MIME-Version: 1.0\\n"','"Content-Type: text/plain; charset=UTF-8\\n"','"Content-Transfer-Encoding: 8bit\\n"','']
for r in rows:
 for form,s in r['source'].items():lines += [f"#: {r['source_id']}",f"msgctxt {q(form)}",f"msgid {q(s)}",f"msgstr {q(r['target_after'][form])}",'']
(b/'integration_jira-batch-0001.sv.po').write_text('\n'.join(lines))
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
