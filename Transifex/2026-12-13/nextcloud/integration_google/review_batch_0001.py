import json,re,urllib.request
from pathlib import Path
b=Path(__file__).parent;live=json.loads((b/'integration_google-live.json').read_text())['rows']
fix={
2:'Uppdateringstoken saknas i Googles svar.',
4:'Fel vid OAuth-utbytena',
6:{'one':'%n foto importerades från Google.','other':'%n foton importerades från Google.'},
7:{'one':'%n fil importerades från Google Drive.','other':'%n filer importerades från Google Drive.'},
11:'Import från Google Kalender',
14:'Google-integrering',
16:'Med Google-integreringen kan du automatiskt migrera dina Google-kalendrar, kontakter och filer till Nextcloud.',
17:'Googles administrationsinställningar har sparats',
18:'Det gick inte att spara Googles administrationsinställningar',
19:'Om du vill tillåta att användarna i Nextcloud autentiserar sig med Google skapar du en OAuth-applikation i Google-inställningarna.',
21:'Gå till ”APIs & Services” → ”Credentials” och klicka på ”+ CREATE CREDENTIALS” → ”OAuth client ID”.',
22:'Välj ”Web application” som ”Application type” och ge applikationen ett namn.',
23:'Google kan kräva att du verifierar webbplatsen för att OAuth ska fungera. Det gör du i Google Search Console.',
24:'Google Search Console',
25:'Ange följande som ”Authorized redirect URI”: ',
27:'Gå slutligen till ”APIs & Services” → ”Library” och lägg till följande API:er: ”Google Drive API”, ”Google Calendar API”, ”People API” och ”Google Photos Picker API”.',
28:'Användarna i Nextcloud ser då knappen ”Anslut till Google” i sina personliga inställningar.',
34:'Senaste importjobbet från Google Drive: {date}',
38:'Anslutningsfel till Google:',
39:'Google-inställningarna har sparats',
40:'Det gick inte att spara Google-inställningarna',
42:'Det gick inte att spara Googles OAuth-tillstånd',
47:{'one':'{nbSeen} Google-kontakt hittades. {nbAdded} lades till och {nbUpdated} uppdaterades i {name}','other':'{nbSeen} Google-kontakter hittades. {nbAdded} lades till och {nbUpdated} uppdaterades i {name}'},
48:{'one':'{total} händelse importerades till {name} ({nbAdded} skapades, {nbUpdated} uppdaterades)','other':'{total} händelser importerades till {name} ({nbAdded} skapades, {nbUpdated} uppdaterades)'},
49:'Det gick inte att importera Google Kalender',
50:'Google Foto-väljaren',
51:'Det gick inte att skapa en session för Google Foto-väljaren',
52:'Sessionen har placerats i kö och startar automatiskt när den aktuella importen är klar.',
53:'Importen av foton till katalogen {targetPath} startar',
54:'Det gick inte att starta importen från Google Foto',
56:'Importen av filer till katalogen {targetPath} startar',
58:'Välj var importerade filer ska sparas',
59:'Välj var importerade filer som har delats med mig ska sparas',
60:'Datamigrering från Google',
61:'Ingen Google OAuth-app har konfigurerats. Be Nextcloud-administratören att konfigurera Google i avsnittet för anslutna konton.',
67:'{amount} Google-kontakter + {otherAmount} övriga kontakter',
69:'Importera Google-kontakter till Nextcloud',
70:'Välj vart kontakterna ska importeras',
73:'Importera till adressboken ”{name}”',
78:'Importen har placerats i kö och startar snart…',
80:'Placera ytterligare en session i kö',
81:'Väntar på att du ska slutföra urvalet i Google Foto-fönstret…',
82:'Öppna Google Foto-väljaren',
83:'Avbryt valet av foton',
84:'Avbryt importen av alla foton',
85:'Importkatalog',
86:'Du kan importera upp till 2 000 foton per session. Håll ned Skift och klicka för att välja flera foton samtidigt i Google Foto-väljaren.',
87:'Google inkluderar inte platsdata i importerade foton, och importerade videor kan ha lägre kvalitet än originalfilerna.',
88:'Importen startar automatiskt när du bekräftar urvalet.',
89:'Google Drive',
90:'Ignorera delade filer',
91:'Importformat för Google-dokument',
92:'Importkatalog för delade filer',
93:'Din Google Drive ({formSize} + {formSharedSize} delat med dig)',
96:'Din Google Drive är större än det tillgängliga utrymmet ({formSpace}).',
97:'Avbryt importen från Google Drive',
99:{'one':'{count} session har placerats i kö','other':'{count} sessioner har placerats i kö'},
100:{'one':'{amount} fil importerad ({progress} %)','other':'{amount} filer importerade ({progress} %)'}
}
why={i:'Rättade formulering, terminologi eller typografi efter jämförelse med källan.' for i in fix}
def val(x,f):return x.get(f,'') if isinstance(x,dict) else x
def ph(s):return sorted(re.findall(r'\{[^{}]+\}|%(?:\d+\$)?[sdif]|%n',s))
rows=[]
for i,r in enumerate(live,1):
 src=r['source'];before=r['target'];after=dict(before)
 if i in fix:
  for form in src:after[form]=val(fix[i],form)
 for form,s in src.items():assert ph(s)==ph(after.get(form,'')),(i,form,ph(s),ph(after.get(form,'')))
 assert all(src[f].count('\n')==after[f].count('\n') for f in src),(i,'newlines')
 rows.append({**r,'position':i,'target_before':before,'target_after':after,'decision':'change' if before!=after else 'keep','reason':why.get(i,'Radgranskad mot källtext och sammanhang; den befintliga översättningen behålls.')})
(b/'integration_google-batch-0001-reviewed.json').write_text(json.dumps({'project':'Nextcloud','resource':'integration_google','date':'2026-12-13','batch':'1-100','row_count':len(rows),'rows':rows},ensure_ascii=False,indent=2)+'\n')
def q(s):return '"'+s.replace('\\','\\\\').replace('"','\\"').replace('\n','\\n').replace('\t','\\t')+'"'
lines=['msgid ""','msgstr ""','"Project-Id-Version: Nextcloud Google Integration\\n"','"Language: sv\\n"','"Plural-Forms: nplurals=2; plural=(n != 1);\\n"','"PO-Revision-Date: 2026-12-13 00:00+0000\\n"','"Last-Translator: Swedish review\\n"','"Language-Team: Swedish\\n"','"MIME-Version: 1.0\\n"','"Content-Type: text/plain; charset=UTF-8\\n"','"Content-Transfer-Encoding: 8bit\\n"','']
for r in rows:
 for form,s in r['source'].items():lines += [f"#: {r['source_id']}",f"msgctxt {q(form)}",f"msgid {q(s)}",f"msgstr {q(r['target_after'][form])}",'']
(b/'integration_google-batch-0001.sv.po').write_text('\n'.join(lines))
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
