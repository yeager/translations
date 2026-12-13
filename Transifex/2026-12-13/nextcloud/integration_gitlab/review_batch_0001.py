import json,re,urllib.request
from pathlib import Path
b=Path(__file__).parent;live=json.loads((b/'integration_gitlab-live.json').read_text())['rows']
fix={
2:'Fel vid OAuth-utbytena',
4:'GitLab-kodförråd, ärenden och merge-begäranden',
6:'GitLabs merge-begäranden',
13:'Integrering med GitLabs tjänst för hantering av programvaruutveckling',
14:'GitLab-integreringen tillhandahåller en widget på instrumentpanelen som visar dina viktigaste aviseringar\noch en gemensam sökfunktion för kodförråd, ärenden och merge-begäranden.',
15:'GitLabs administrationsinställningar har sparats',
16:'Det gick inte att spara GitLabs administrationsinställningar',
17:'Om du vill tillåta att användarna i Nextcloud autentiserar sig med OAuth mot en valfri GitLab-instans skapar du en applikation i GitLab-inställningarna och anger dess ID och hemlighet här.',
20:'Ange ”Application ID” och ”Application secret” nedan. Användarna i Nextcloud ser då knappen ”Anslut till GitLab” i sina personliga inställningar om de väljer GitLab-instansen som definieras här.',
21:'OAuth-appens instansadress',
23:'Begränsa URL:en till GitLab-instansen',
25:'ID för din GitLab-applikation',
26:'Appens hemlighet',
28:'Aktivera förhandsvisningar av GitLab-länkar',
30:'Det gick inte att ansluta till GitLab:',
36:'GitLab-inställningarna har sparats',
37:'Det gick inte att spara GitLab-inställningarna',
40:'Filtren för det valda kontot har uppdaterats',
43:'URL till OAuth-instansen',
44:'GitLab-instansens adress',
45:'Krävs av administratören',
48:'Ge tokenen följande omfattningar: ”read_user”, ”read_api” och ”read_repository”.',
51:'Ta bort kontot',
52:'Varning: allt du skriver i sökfältet skickas till GitLab.',
53:'Använd appen Externa webbplatser för att lägga till GitLab i navigeringsfältet:',
56:'Aktivera sökning efter merge-begäranden',
57:'GitLab-konto för widgeten på instrumentpanelen',
58:'Projektfilter för widgeten',
59:'Gruppfilter för widgeten',
61:'Det gick inte att ansluta till GitLab',
66:'Öppen merge-begäran',
67:'Stängd merge-begäran',
68:'Sammanfogad merge-begäran',
69:'Okänd status',
70:'Granskning har begärts',
75:'Tilldelad: {username}',
82:'Röster för',
83:'Röster emot',
87:'Klicka för att expandera kommentaren',
88:'Det gick inte att spara OAuth-tillståndet för GitLab'
}
why={2:'Återställde pluralen i OAuth-utbyten.',4:'Använde GitLabs etablerade term merge-begäran.',6:'Gjorde produktnamnet genitiv och termen konsekvent.',13:'Rättade den tunga och oklara översättningen av development management.',14:'Ersatte provider-jargong med funktionell beskrivning och bevarade radbrytningen.',15:'Använde konsekvent administrationsinställningar.',16:'Samma term som i meddelandet om lyckad sparning.',17:'Gjorde Nextcloud-användarna till tydligt subjekt och förenklade konstruktionen.',20:'Förbättrade flytet och behöll GitLabs fältnamn.',21:'Gjorde rubriken kort och naturlig.',23:'Gjorde URL-begränsningen tydlig.',25:'Behöll appnamnet och gjorde frasen idiomatisk.',26:'Rättade den oidiomatiska sammansättningen.',28:'Gjorde prepositionen idiomatisk.',30:'Skrev felmeddelandet naturligt.',36:'Använde samma term som i administrationsinställningarna.',37:'Använde samma term som i administrationsinställningarna.',40:'Bibehöll fungerande formulering och tydliggjorde att kontot är valt.',43:'Gjorde rubriken naturlig.',44:'Gjorde instansrelationen tydlig.',45:'Översatte enforced med naturlig svenska i statusetiketten.',48:'Använde GitLabs korrekta term omfattningar för token-scopes.',51:'Gjorde åtgärdstexten bestämd och naturlig.',52:'Förbättrade svensk interpunktion.',53:'Behöll appnamnet och lade till kolon som introducerar nästa del.',56:'Använde konsekvent term för merge requests.',57:'Skrev ut dashboard och gjorde widgetreferensen tydlig.',58:'Gjorde relationen till widgeten tydlig.',59:'Gjorde relationen till widgeten tydlig.',61:'Skrev felmeddelandet idiomatiskt.',66:'Bevarade status och använde GitLab-termen.',67:'Bevarade status och använde GitLab-termen.',68:'Bevarade status och använde GitLab-termen.',69:'Översatte state som status i UI-sammanhang.',70:'Gjorde statusfrasen idiomatisk.',75:'Gjorde etiketten tydlig.',82:'Översatte upvotes som röster för.',83:'Översatte downvotes som röster emot.',87:'Översatte expand som expandera.',88:'Gjorde OAuth-tillstånd tydligare i GitLab-sammanhang.'}
def ph(s):return sorted(re.findall(r'\{[^{}]+\}|%(?:\d+\$)?[sdif]|%n',s))
rows=[]
for i,r in enumerate(live,1):
 src=r['source'];before=r['target'];after=dict(before)
 if i in fix:assert set(src)==set(before)=={'other'};after['other']=fix[i]
 for form,s in src.items():assert ph(s)==ph(after.get(form,'')),(i,ph(s),ph(after.get(form,'')))
 assert all(src[f].count('\n')==after[f].count('\n') for f in src),i
 rows.append({**r,'position':i,'target_before':before,'target_after':after,'decision':'change' if before!=after else 'keep','reason':why.get(i,'Radgranskad mot källtext och sammanhang; den befintliga översättningen behålls.')})
(b/'integration_gitlab-batch-0001-reviewed.json').write_text(json.dumps({'project':'Nextcloud','resource':'integration_gitlab','date':'2026-12-13','batch':'1-88','row_count':len(rows),'rows':rows},ensure_ascii=False,indent=2)+'\n')
def q(s):return '"'+s.replace('\\','\\\\').replace('"','\\"').replace('\n','\\n').replace('\t','\\t')+'"'
lines=['msgid ""','msgstr ""','"Project-Id-Version: Nextcloud GitLab Integration\\n"','"Language: sv\\n"','"Plural-Forms: nplurals=2; plural=(n != 1);\\n"','"PO-Revision-Date: 2026-12-13 00:00+0000\\n"','"Last-Translator: Swedish review\\n"','"Language-Team: Swedish\\n"','"MIME-Version: 1.0\\n"','"Content-Type: text/plain; charset=UTF-8\\n"','"Content-Transfer-Encoding: 8bit\\n"','']
for r in rows:
 for form,s in r['source'].items():lines += [f"#: {r['source_id']}",f"msgctxt {q(form)}",f"msgid {q(s)}",f"msgstr {q(r['target_after'][form])}",'']
(b/'integration_gitlab-batch-0001.sv.po').write_text('\n'.join(lines))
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
