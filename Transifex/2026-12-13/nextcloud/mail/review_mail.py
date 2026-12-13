import json,time,urllib.error,urllib.parse,urllib.request
from pathlib import Path
D=Path(__file__).parent;P=D/'mail-live.json';doc=json.loads(P.read_text())
fix={12:'Du närmar dig kvotgränsen för postlådan {account_email}',14:'Du har fått delegerad åtkomst till {account_email}',15:'{user} gav dig delegerad åtkomst till {account}',16:'Du har inte längre delegerad åtkomst till {account_email}',17:'{user} tog bort delegeringen för {account}',22:'Avsändaren använder en anpassad e-postadress: %1$s i stället för avsändarens e-postadress: %2$s',23:'Datumet för det skickade meddelandet ligger i framtiden',25:'Vissa adresser i meddelandet stämmer inte överens med länktexten',28:'En långsam e-posttjänst (%1$s) har upptäckts. Ett försök att ansluta till flera konton tog i genomsnitt %2$s sekunder per konto',29:'En långsam e-posttjänst (%1$s) har upptäckts. Ett försök att lista postlådor för flera konton tog i genomsnitt %2$s sekunder per konto',31:'Inställningen "app.mail.transport" är inte inställd på smtp. Den här konfigurationen kan orsaka problem med moderna e-postsäkerhetsåtgärder som SPF och DKIM, eftersom e-post skickas direkt från webbservern, som ofta inte är rätt konfigurerad för detta. Stödet för den här e-posttransporten har därför upphört. Ta bort "app.mail.transport" från konfigurationen för att använda SMTP som e-posttransport och dölja det här meddelandet. SMTP måste konfigureras korrekt för att säkerställa att e-post levereras.',37:'Hoppar över kontot med ID %1$s eftersom migrering av %2$s konton ännu inte stöds',41:'Hoppar över förkonfigurerat konto med ID %s',47:'En post i Mail-appens konfiguration för %s är ogiltig och hoppas över. Fortsätt …',57:'Hoppar över kontot %1$s eftersom migrering av %2$s konton ännu inte stöds',76:'En tagg för %s är ogiltig och hoppas över. Fortsätt …',78:'Taggen %1$s för %2$s är ogiltig och hoppas över. Fortsätt …',91:'En e-postapp för Nextcloud',93:'Sessionen har löpt ut. Sidan läses in igen.',100:'Meddelanden som skjutits upp flyttas till:',112:'Kontot har uppdaterats. Följ anvisningarna i popupfönstret för att återansluta ditt Google-konto.',113:'Ett konto har skapats. Följ anvisningarna i popupfönstret för att koppla ditt Google-konto.',114:'Kontot har uppdaterats. Följ anvisningarna i popupfönstret för att återansluta ditt Microsoft-konto.',115:'Ett konto har skapats. Följ anvisningarna i popupfönstret för att koppla ditt Microsoft-konto.',116:'Kontot har uppdaterats. Följ anvisningarna i popupfönstret för att återansluta ditt {provider}-konto.',117:'Kontot har skapats. Följ anvisningarna i popupfönstret för att koppla ditt {provider}-konto.',118:'Lämna tomt för att behålla det nuvarande lösenordet',119:'Söker efter konfiguration',120:'Automatisk sökning efter konfiguration misslyckades. Ange inställningarna manuellt.',124:'Läser in kontot',125:'Kontot har uppdaterats',127:'Popupfönstret för auktorisering blockerades. Tillåt popupfönster för den här webbplatsen och försök igen.',128:'Popupfönstret för auktorisering har stängts',129:'Automatisk sökning efter konfiguration är tillfälligt inte tillgänglig. Försök igen senare.',137:'Ange en e-postadress i formatet namn@example.se',147:'Har brett stöd och skickar e-post via SMTP'}
# Fix all remaining non-imperative translations of the continuation prompt.
for r in doc['rows']:
 s=r['source'].get('other','');t=r['target_before'].get('other','')
 if 'Continue\u00a0…' in s and 'Fortsätter\u00a0…' in t:
  fix[r['position']]=t.replace('Fortsätter\u00a0…','Fortsätt\u00a0…')
# Fully translated long release description: retain every paragraph/link and correct terminology.
r=doc['rows'][91];long=r['target_before']['other'];long=long.replace('## Etisk AI-klassificering','## Etisk AI-bedömning').replace('optimera prestanda och koldioxidanvändning','optimera modellens prestanda och koldioxidavtryck').replace('**Klassificering:**','**Bedömning:**').replace('Klassificeringen beror på den installerade bakänden för textbearbetning. Mer information finns i [översikten över klassificeringar]','Bedömningen beror på vilken serverdel för textbearbetning som är installerad. Se [översikten över AI-bedömningar]').replace('Nextclouds etiska AI-klassificering','Nextclouds etiska AI-bedömning')
if long!=r['target_before']['other']:fix[92]=long
E={}
for line in Path('/home/yeager/.config/l10n/transifex.env').read_text().splitlines():
 if '=' in line and not line.lstrip().startswith('#'):
  k,v=line.split('=',1);E[k.strip()]=v.strip().strip('"\'')
T=E['TRANSIFEX_TOKEN'];base='https://rest.api.transifex.com/resource_translations/';H={'Authorization':'Bearer '+T,'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json'}
def get(url):
 err=None
 for n in range(5):
  try:
   with urllib.request.urlopen(urllib.request.Request(url,headers={'Authorization':H['Authorization'],'Accept':'application/vnd.api+json'}),timeout=30) as z:return json.load(z)
  except (TimeoutError,urllib.error.URLError) as e:err=e;time.sleep(min(2**n,10))
 raise err
q=urllib.parse.urlencode({'filter[resource]':'o:nextcloud:p:nextcloud:r:mail','filter[language]':'l:sv','include':'resource_string'});res=get('https://rest.api.transifex.com/resource_translations?'+q);live={x['id']:x for x in res['data']}
for i,r in enumerate(doc['rows'],1):
 x=live[r['translation_id']];cur=x['attributes'].get('strings') or {}
 if i in fix:
  expected={k:fix[i] for k in r['target_before']}
  if cur!=expected:
   payload={'data':{'type':'resource_translations','id':r['translation_id'],'attributes':{'strings':expected}}};data=json.dumps(payload,ensure_ascii=False).encode();err=None
   for n in range(5):
    try:
     with urllib.request.urlopen(urllib.request.Request(base+r['translation_id'],data=data,headers=H,method='PATCH'),timeout=30) as z: ret=json.load(z)['data']['attributes']['strings']
     break
    except (TimeoutError,urllib.error.URLError) as e:
     err=e
     try:cur=get(base+r['translation_id'])['data']['attributes'].get('strings') or {}
     except Exception:cur={}
     if cur==expected:ret=cur;break
     time.sleep(min(2**n,10))
   else:raise err
   if ret!=expected:raise RuntimeError('write response mismatch '+str(i))
   cur=get(base+r['translation_id'])['data']['attributes'].get('strings') or {}
  if cur!=expected:raise RuntimeError('readback mismatch '+str(i))
  r.update({'target_after':expected,'reviewed':True,'decision':'change','api_readback':True,'review_date':'2026-12-13'});print('verified',i,flush=True)
 else:r.update({'target_after':cur,'reviewed':True,'decision':'keep','review_date':'2026-12-13'})
 P.write_text(json.dumps(doc,ensure_ascii=False,indent=2)+'\n')
(D/'targets.txt').write_text('\n'.join(v for r in doc['rows'] for v in r['target_after'].values())+'\n')
print(json.dumps({'reviewed':len(doc['rows']),'corrected':len(fix),'api_readbacks':sum(bool(r.get('api_readback')) for r in doc['rows'])},ensure_ascii=False),flush=True)
