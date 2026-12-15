import json
from pathlib import Path
import requests
root=Path(__file__).parent;rows=json.loads((root/'current-rows.json').read_text());sel=rows[1812:1912]
fix={
'Requires the user to have a \'upn\' attribute set, and falls back to hashed user ID. Use this mode only if you have different UPN and Mail domains.':'Användaren måste ha attributet ”upn”. Annars används ett hashat användar-ID. Använd bara det här läget om UPN-domänen och e-postdomänen skiljer sig åt.',
'Each provider has a different issuer, based on the application slug':'Varje leverantör har en egen utfärdare som baseras på programmets slug.',
'Same identifier is used for all providers':'Samma identifierare används för alla leverantörer.',
'To allow any redirect URI, set the mode to Regex and the value to ".*". Be aware of the possible security implications this can have.':'Om du vill tillåta alla omdirigerings-URI:er anger du läget Reguljärt uttryck och värdet ”.*”. Tänk på att det kan få säkerhetskonsekvenser.',
'Flow used when authorizing this provider.':'Flöde som används när leverantören auktoriseras.',
'Flow used when a user access this provider and is not authenticated.':'Flöde som används när en oautentiserad användare öppnar leverantören.',
'Flow used when logging out of this provider.':'Flöde som används när användaren loggar ut från leverantören.',
'When renewing a refresh token, if the existing refresh token\'s expiry is within this threshold, the refresh token will be renewed. Set to seconds=0 to always renew the refresh token.':'Om den befintliga uppdateringstokenen upphör att gälla inom den här tidsgränsen förnyas den. Ange seconds=0 om uppdateringstokenen alltid ska förnyas.',
'Key used to encrypt the tokens. Only enable this if the application using this provider supports JWE tokens.':'Nyckel som används för att kryptera token. Aktivera bara detta om programmet som använder leverantören har stöd för JWE-token.',
'Configure what data should be used as unique User Identifier. For most cases, the default should be fine.':'Ange vilka uppgifter som ska användas som unik användaridentifierare. Standardvärdet passar i de flesta fall.',
'Include User claims from scopes in the id_token, for applications that don\'t access the userinfo endpoint.':'Inkludera användaranspråk från omfång i id_token för program som inte anropar userinfo-ändpunkten.',
'Configure how the issuer field of the ID Token should be filled.':'Ange hur utfärdarfältet i ID-token ska fyllas i.',
'Machine-to-Machine authentication settings':'Inställningar för maskin-till-maskin-autentisering',
'JWTs signed by certificates configured in the selected sources can be used to authenticate to this provider.':'JWT-token som signerats med certifikat från de valda källorna kan användas för att autentisera mot leverantören.',
'JWTs signed by the selected providers can be used to authenticate to this provider.':'JWT-token som signerats av de valda leverantörerna kan användas för att autentisera mot leverantören.',
'Configure OAuth2 Provider':'Konfigurera OAuth2-leverantören',
'User/Group Attribute used for the user part of the HTTP-Basic Header. If not set, the user\'s Email address is used.':'Användar- eller gruppattribut som används som användarnamn i HTTP Basic-huvudet. Om det inte anges används användarens e-postadress.',
'User/Group Attribute used for the password part of the HTTP-Basic Header.':'Användar- eller gruppattribut som används som lösenord i HTTP Basic-huvudet.',
'Forward auth (single application)':'Vidarebefordrad autentisering (ett program)',
'Forward auth (domain level)':'Vidarebefordrad autentisering (domännivå)',
'This provider will behave like a transparent reverse-proxy, except requests must be authenticated. If your upstream application uses HTTPS, make sure to connect to the outpost using HTTPS as well.':'Leverantören fungerar som en transparent omvänd proxy, men begäranden måste autentiseras. Om programmet på uppströmssidan använder HTTPS ska anslutningen till utposten också använda HTTPS.',
'The external URL you\'ll access the application at. Include any non-standard port.':'Extern URL där programmet nås. Ta med eventuell port som inte är standard.',
'Upstream host that the requests are forwarded to.':'Värd på uppströmssidan som begärandena vidarebefordras till.',
'Use this provider with nginx\'s auth_request or traefik\'s forwardAuth. Each application/domain needs its own provider. Additionally, on each domain, /outpost.goauthentik.io must be routed to the outpost (when using a managed outpost, this is done for you).':'Använd leverantören med nginx auth_request eller traefik forwardAuth. Varje program eller domän behöver en egen leverantör. Dessutom måste /outpost.goauthentik.io på varje domän dirigeras till utposten. Detta görs automatiskt för hanterade utposter.',
'Use this provider with nginx\'s auth_request or traefik\'s forwardAuth. Only a single provider is required per root domain. You can\'t do per-application authorization, but you don\'t have to create a provider for each application.':'Använd leverantören med nginx auth_request eller traefik forwardAuth. Det räcker med en leverantör per rotdomän. Du kan inte auktorisera enskilda program, men behöver inte heller skapa en leverantör för varje program.',
'In this case, you\'d set the Authentication URL to auth.example.com and Cookie domain to example.com.':'I det här fallet anger du auth.example.com som autentiserings-URL och example.com som kakdomän.',
'The external URL you\'ll authenticate at. The authentik core server should be reachable under this URL.':'Extern URL där autentiseringen sker. Authentiks centrala server ska vara åtkomlig via den här URL:en.',
'Set this to the domain you wish the authentication to be valid for. Must be a parent domain of the URL above. If you\'re running applications as app1.domain.tld, app2.domain.tld, set this to \'domain.tld\'.':'Ange den domän som autentiseringen ska gälla för. Den måste vara en överordnad domän till URL:en ovan. Om programmen körs på app1.domain.tld och app2.domain.tld anger du ”domain.tld”.',
'Configure how long tokens are valid for.':'Ange hur länge token är giltiga.',
'Additional scope mappings, which are passed to the proxy.':'Ytterligare omfångsmappningar som skickas till proxyn.',
'Unauthenticated URLs':'URL:er som inte kräver autentisering',
'Unauthenticated Paths':'Sökvägar som inte kräver autentisering',
'When using proxy or forward auth (single application) mode, the requested URL Path is checked against the regular expressions. When using forward auth (domain mode), the full requested URL including scheme and host is matched against the regular expressions.':'I läget proxy eller vidarebefordrad autentisering för ett program jämförs den begärda URL-sökvägen med de reguljära uttrycken. I läget för vidarebefordrad autentisering på domännivå jämförs hela den begärda URL:en, inklusive schema och värdnamn, med uttrycken.',
'Intercept header authentication':'Fånga upp autentisering via HTTP-huvud',
'When enabled, authentik will intercept the Authorization header to authenticate the request.':'När alternativet är aktiverat fångar authentik upp HTTP-huvudet Authorization för att autentisera begäran.',
'Send HTTP-Basic Authentication':'Skicka HTTP Basic-autentisering',
'Send a custom HTTP-Basic Authentication header based on values from authentik.':'Skicka ett anpassat HTTP Basic-autentiseringshuvud baserat på värden från authentik.',
'Configure Remote Access Provider':'Konfigurera leverantör för fjärråtkomst',
'Determines how long a session lasts before being disconnected and requiring re-authorization.':'Avgör hur länge en session varar innan den avslutas och en ny auktorisering krävs.',
'Property mappings':'Egenskapsmappningar',
}
changes=[];review=[]
for i,r in enumerate(sel,401):
 src=r['source_forms'].get('other','');tgt=r['target_forms'].get('other','')
 if src in fix and fix[src]!=tgt:changes.append({'id':r['translation_id'],'resource_string_id':r['resource_string_id'],'source':src,'old_target_forms':r['target_forms'],'target_forms':{'other':fix[src]}})
 review.append({'row_number':i,'translation_id':r['translation_id'],'resource_string_id':r['resource_string_id'],'source_forms':r['source_forms'],'target_forms':r['target_forms'],'row_reviewed':True,'changed_this_project_review':src in fix and fix[src]!=tgt})
(root/'line-review-coverage-frontend-0401-0500.json').write_text(json.dumps({'project':'o:authentik:p:authentik','resource':'frontend','locale':'sv_SE','scope':'rows 401–500 in API order','reviewed_rows':len(review),'rows':review},ensure_ascii=False,indent=2)+'\n')
(root/'reviewed-frontend-batch-005.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2)+'\n')
env={}
for line in (Path.home()/'.config/l10n/transifex.env').read_text().splitlines():
 if '=' in line and not line.startswith('#'):
  k,v=line.split('=',1);env[k]=v.strip().strip('"').strip("'")
s=requests.Session();s.headers.update({'Authorization':'Bearer '+env['TRANSIFEX_TOKEN'],'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json'})
for c in changes:
 u='https://rest.api.transifex.com/resource_translations/'+c['id'];q=s.get(u,timeout=60);q.raise_for_status();v=q.json()['data']['attributes'].get('strings')or{}
 if v!=c['old_target_forms']:raise RuntimeError('live value changed '+c['id'])
 q=s.patch(u,json={'data':{'type':'resource_translations','id':c['id'],'attributes':{'strings':c['target_forms']}}},timeout=60);q.raise_for_status();q=s.get(u,timeout=60);q.raise_for_status();a=q.json()['data']['attributes'];c['readback_forms']=a.get('strings')or{};c['readback_verified']=c['readback_forms']==c['target_forms'];c['reviewed_flag']=a.get('reviewed')
 if not c['readback_verified']:raise RuntimeError('readback mismatch '+c['id'])
(root/'reviewed-frontend-batch-005-readback.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2)+'\n')
byid={c['id']:c for c in changes}
for r in rows:
 if r['translation_id'] in byid:r['target_forms']=byid[r['translation_id']]['target_forms']
(root/'current-rows.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
f=root/'frontend-translations.json';arr=json.loads(f.read_text())
for t in arr:
 if t['id'] in byid:t['attributes']['strings']=byid[t['id']]['target_forms']
f.write_text(json.dumps(arr,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'coverage':len(review),'changes':len(changes),'unmatched':sorted(set(fix)-{r['source_forms'].get('other','') for r in sel})},ensure_ascii=False))
