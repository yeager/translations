import json, time, urllib.error, urllib.parse, urllib.request
from pathlib import Path
D=Path(__file__).parent; P=D/'libresign-live.json'; doc=json.loads(P.read_text())
fix={
4:'{signer} avvisade signeringsbegäran för {file}',9:'En signeringsbegäran har <strong>avvisats</strong>',14:'Ingen certifikatfil har angetts',16:'Ett nytt lösenord för dokumentsignering har skapats.',20:'Det går inte att lägga till filer i ett kuvert som inte är i utkastläge',28:'Det gick inte att ladda upp identitetshandlingen.',29:'Det gick inte att avvisa identitetshandlingen.',33:'Det gick inte att skicka aviseringen. Kontakta administratören.',35:'Vissa aviseringskanaler kunde inte bekräftas. Andra kan ha tagit emot meddelandet. Kontrollera med mottagaren innan du försöker igen.',39:'Filen signerades',40:'Det gick inte att behandla avslaget på signeringsbegäran.',42:'Förnyelsen lyckades. Öppna länken igen.',46:'Elementet skapades',47:'Elementen skapades',48:'Elementen hittades inte',50:'Elementet hittades inte',51:'Elementet uppdaterades',52:'Det synliga elementet har tagits bort',54:'Den uppladdade filen är större än gränsen i PHP-direktivet upload_max_filesize i php.ini',56:'Filen har bara laddats upp delvis',58:'En tillfällig mapp saknas',59:'Det gick inte att skriva filen till disk',68:'Identitetshandling',82:'Redo att signera',87:'Avbruten',92:'Inte signerad',106:'Verifiera via %s.',107:'Administratören har inte konfigurerat LibreSign än. Vänta.',109:'Certifikatet är betrott.',111:'Ogiltig signeringsmotor',112:'Rotcertifikatdata saknas',113:'Ogiltiga data för att skapa certifikat',115:'Du har inte behörighet för den här åtgärden.',116:'Lösenord för signering saknas. Skapa ett lösenord för signering.',117:'Värdnamnet följer inte reglerna för lokal åtkomst.',122:'Textens riktning för sidfoten (ltr eller rtl beroende på språk)',124:'Bild av QR-kod i Base64-format för dokumentvalidering',127:'Lista med undertecknare med fälten "displayName" och tidsstämpeln "signed"',137:'Din identitetshandling avvisades',141:'Stäng avisering',144:'Du måste ange en e-postadress. Du kan göra det i din profil.',145:'Ogiltig e-postadress',146:'Lösenord för signering krävs',147:'Ogiltig fil har angetts. Filen måste vara av typen .pfx.',150:'Ogiltig metod för identitetsverifiering'}
E={}
for line in Path('/home/yeager/.config/l10n/transifex.env').read_text().splitlines():
 if '=' in line and not line.lstrip().startswith('#'):
  k,v=line.split('=',1); E[k.strip()]=v.strip().strip('"\'')
T=E['TRANSIFEX_TOKEN'];base='https://rest.api.transifex.com/resource_translations/';H={'Authorization':'Bearer '+T,'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json'}
def get(url):
 for attempt in range(4):
  try:
   with urllib.request.urlopen(urllib.request.Request(url,headers={'Authorization':H['Authorization'],'Accept':H['Accept']}),timeout=45) as z:return json.load(z)
  except (TimeoutError,urllib.error.URLError) as e:
   if attempt==3:raise
   time.sleep(2**attempt)
def patch(url,body):
 data=json.dumps(body,ensure_ascii=False).encode()
 for attempt in range(4):
  try:
   with urllib.request.urlopen(urllib.request.Request(url,data=data,headers=H,method='PATCH'),timeout=45) as z:return json.load(z)
  except (TimeoutError,urllib.error.URLError) as e:
   # Timeout can occur after server committed. Read before any retry.
   try:
    live=get(url)['data']['attributes'].get('strings') or {}
    if live==body['data']['attributes']['strings']:return {'data':{'attributes':{'strings':live}}}
   except Exception:pass
   if attempt==3:raise
   time.sleep(2**attempt)
q=urllib.parse.urlencode({'filter[resource]':'o:nextcloud:p:nextcloud:r:libresign','filter[language]':'l:sv','include':'resource_string'});response=get('https://rest.api.transifex.com/resource_translations?'+q);live={x['id']:x for x in response['data']}
for i,r in enumerate(doc['rows'],1):
 x=live[r['translation_id']];cur=x['attributes'].get('strings') or {};sid=r['source_id'];
 if i in fix:
  expected={k:fix[i] for k in r['target_before']};
  if cur!=expected:
   body={'data':{'type':'resource_translations','id':r['translation_id'],'attributes':{'strings':expected}}};patch(base+r['translation_id'],body)
   cur=get(base+r['translation_id'])['data']['attributes'].get('strings') or {}
  if cur!=expected:raise RuntimeError('readback mismatch row '+str(i))
  r.update({'target_after':expected,'reviewed':True,'decision':'change','api_readback':True,'review_date':'2026-12-13'})
 else:r.update({'target_after':cur,'reviewed':True,'decision':'keep','review_date':'2026-12-13'})
 P.write_text(json.dumps(doc,ensure_ascii=False,indent=2)+'\n')
 if i in fix: print('verified',i,flush=True)
(D/'targets.txt').write_text('\n'.join(v for r in doc['rows'] for v in r['target_after'].values())+'\n')
print(json.dumps({'reviewed':len(doc['rows']),'corrected':len(fix),'api_readbacks':sum(bool(r.get('api_readback')) for r in doc['rows'])},ensure_ascii=False),flush=True)
