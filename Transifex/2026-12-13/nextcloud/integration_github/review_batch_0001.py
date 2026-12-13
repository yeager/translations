import json,re,urllib.request
from pathlib import Path
b=Path(__file__).parent;live=json.loads((b/'integration_github-live.json').read_text())['rows']
fix={
2:'Det gick inte att hämta OAuth-åtkomsttoken',
3:'Ett fel uppstod vid OAuth-utbytena',
6:{'one':'Du har %n ny oläst avisering om nyligen inträffad aktivitet på GitHub.','other':'Du har %n nya olästa aviseringar om nyligen inträffad aktivitet på GitHub.'},
7:'Permanent länk till kod på GitHub',
8:'GitHub-ärenden, pull-begäranden och kommentarer',
10:'GitHub-ärenden och pull-begäranden',
17:'Integrering med GitHubs tjänst för hantering av programvaruutveckling',
18:'GitHub-integreringen tillhandahåller en widget på instrumentpanelen som visar dina viktigaste aviseringar\noch en gemensam sökfunktion för kodförråd, ärenden och pull-begäranden. Den visar även länkar till ärenden, pull-begäranden\noch kommentarer i Talk och Text.',
19:'GitHubs administrationsinställningar har sparats',
20:'Det gick inte att spara GitHubs administrationsinställningar',
21:'Om du vill tillåta att användarna i Nextcloud autentiserar sig mot {githubUrl} med OAuth skapar du en OAuth-applikation i GitHub-inställningarna.',
23:'Ange värden för ”Application name”, ”Homepage URL” och ”Application description” som är begripliga för användarna i Nextcloud, eftersom de visas när användarna ansluter till GitHub med din OAuth-app.',
24:'Ange följande som ”Authorization callback URL”: ',
25:'Ange OAuth-appens ”Client ID” och ”Client secret” nedan.',
28:'Klient-ID för din GitHub-applikation',
30:'Klienthemlighet för din GitHub-applikation',
31:'Användare som inte har anslutit till GitHub använder standardåtkomsttoken för länkförhandsvisningar och gemensam sökning.',
40:'Aktivera aviseringar om nya olästa aviseringar från GitHub',
44:'GitHub-inställningarna har sparats',
46:'Det gick inte att spara GitHub-inställningarna',
49:'Du kan ange en personlig åtkomsttoken manuellt eller ansluta via OAuth ',
50:'När du skapar en personlig åtkomsttoken ska du ge den minst följande omfattningar: ”read:user”, ”user:email” och ”notifications”. Lägg även till omfattningen ”repo” om du vill förhandsvisa länkar till privata kodförråd.',
51:'Personliga åtkomsttoken för GitHub',
52:'Personlig åtkomsttoken',
53:'Anslut till GitHub med en personlig åtkomsttoken',
59:'Varning: allt du skriver i sökfältet skickas till GitHub.',
62:'Sluta prenumerera',
67:'Prenumerationen avslutades',
70:'Rad {begin}–{end}',
75:'Klicka för att fälla ihop eller expandera innehållet',
77:'Ärende stängt eftersom det inte ska genomföras',
79:'Öppet utkast till pull-begäran',
83:'Okänd status',
85:'Granskning har begärts',
92:'Tilldelad: {login}',
96:'Klicka för att expandera kommentaren',
98:'Det gick inte att spara OAuth-tillståndet för GitHub'
}
why={2:'Skrev ut sammansättningen med bindestreck enligt svensk typografi.',3:'Återställde pluralen i OAuth-utbyten.',6:'Gjorde formuleringen idiomatisk och korrekt för båda pluralformerna.',7:'Klargjorde att permalänken gäller kod på GitHub.',8:'Behöll etablerad GitHub-terminologi med jämn sammansättning.',10:'Behöll konsekvent term för GitHub-ärenden och pull-begäranden.',17:'Rättade den tunga och oklara översättningen av development management.',18:'Ersatte provider-jargong med funktionella beskrivningar och bibehöll radbrytningar.',19:'Använde konsekvent administrationsinställningar.',20:'Använde samma term som i meddelandet om lyckad sparning.',21:'Gjorde Nextcloud-användarna till tydligt subjekt och preciserade var appen skapas.',23:'Gjorde meningen smidigare och behöll GitHubs fältnamn.',24:'Gjorde instruktionen naturlig och bevarade avslutande blanksteg som sammanfogar följande URL.',25:'Behöll de faktiska GitHub-fältnamnen.',28:'Använde fullständigt produktnamn konsekvent.',30:'Använde fullständigt produktnamn konsekvent.',31:'Rättade grammatiken och tydliggjorde vilka användare som använder token.',40:'Tog bort den upprepade, svårtolkade konstruktionen.',44:'Använde samma term som på inställningssidan.',46:'Använde samma term som på inställningssidan.',49:'Bevarade avsiktligt blanksteg före fortsättningen av källsträngen.',50:'Använde GitHubs korrekta term omfattning (scope) konsekvent och förtydligade privata kodförråd.',51:'Gjorde termen komplett och konsekvent.',52:'Använde etablerad sammansatt term.',53:'Gjorde token-termen konsekvent.',59:'Förbättrade svensk interpunktion.',62:'Gjorde åtgärden direkt och idiomatisk.',67:'Skrev statusmeddelandet på naturlig svenska.',70:'Använde svenskt intervallstreck.',75:'Använde korrekta motsatsverb för fold/unfold.',77:'Översatte GitHubs status ”not planned” tydligt.',79:'Gjorde ordningsföljden idiomatisk.',83:'Översatte state som status i detta UI-sammanhang.',85:'Gjorde statusfrasen idiomatisk.',92:'Gjorde etiketten tydlig.',96:'Översatte unfold som expandera.',98:'Gjorde OAuth-tillstånd tydligare i GitHub-sammanhang.'}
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
(b/'integration_github-batch-0001-reviewed.json').write_text(json.dumps({'project':'Nextcloud','resource':'integration_github','date':'2026-12-13','batch':'1-98','row_count':len(rows),'rows':rows},ensure_ascii=False,indent=2)+'\n')
def q(s):return '"'+s.replace('\\','\\\\').replace('"','\\"').replace('\n','\\n').replace('\t','\\t')+'"'
lines=['msgid ""','msgstr ""','"Project-Id-Version: Nextcloud GitHub Integration\\n"','"Language: sv\\n"','"Plural-Forms: nplurals=2; plural=(n != 1);\\n"','"PO-Revision-Date: 2026-12-13 00:00+0000\\n"','"Last-Translator: Swedish review\\n"','"Language-Team: Swedish\\n"','"MIME-Version: 1.0\\n"','"Content-Type: text/plain; charset=UTF-8\\n"','"Content-Transfer-Encoding: 8bit\\n"','']
for r in rows:
 for form,s in r['source'].items():lines += [f"#: {r['source_id']}",f"msgctxt {q(form)}",f"msgid {q(s)}",f"msgstr {q(r['target_after'][form])}",'']
(b/'integration_github-batch-0001.sv.po').write_text('\n'.join(lines))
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
