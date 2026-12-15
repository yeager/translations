import json, os, re, time
from pathlib import Path
import requests
root=Path(__file__).parent
rows=json.loads((root/'current-rows.json').read_text())
sel=rows[560:680]
# Correction proposals keyed by the exact English source string.
fix={
'Bad Request':'Ogiltig begäran',
'Controls the number of objects synced in a single task':'Styr hur många objekt som synkroniseras i en enskild körning',
'Timeout for synchronization of a single page':'Tidsgräns för synkronisering av en enskild sida',
"%(value)s is not in the correct format of 'hours=3;minutes=1'.":"%(value)s har fel format. Förväntat format: 'hours=3;minutes=1'.",
'You can only use an empty kubeconfig when connecting to a local cluster.':'Du kan bara använda en tom kubeconfig vid anslutning till ett lokalt kluster.',
'Invalid kubeconfig':'Ogiltig kubeconfig',
'If enabled, use the local connection. Required Docker socket/Kubernetes Integration':'Använd den lokala anslutningen om alternativet är aktiverat. Docker-socket eller Kubernetes-integrering krävs.',
'Outpost Service-Connection':'Tjänstanslutning för utpost',
'Outpost Service-Connections':'Tjänstanslutningar för utposter',
'CA which the endpoint\'s Certificate is verified against. Can be left empty for no validation.':'CA-certifikat som används för att verifiera slutpunktens certifikat. Lämna tomt om ingen validering ska göras.',
'Certificate/Key used for authentication. Can be left empty for no authentication.':'Certifikat/nyckel som används för autentisering. Lämna tomt om autentisering inte ska användas.',
'Docker Service-Connection':'Docker-tjänstanslutning',
'Docker Service-Connections':'Docker-tjänstanslutningar',
'Paste your kubeconfig here. authentik will automatically use the currently selected context.':'Klistra in din kubeconfig här. authentik använder automatiskt den valda kontexten.',
'Verify SSL Certificates of the Kubernetes API endpoint':'Verifiera SSL-certifikaten för Kubernetes API-slutpunkten',
'Kubernetes Service-Connection':'Kubernetes-tjänstanslutning',
'Kubernetes Service-Connections':'Kubernetes-tjänstanslutningar',
'Select Service-Connection authentik should use to manage this outpost. Leave empty if authentik should not handle the deployment.':'Välj den tjänstanslutning som authentik ska använda för att hantera utposten. Lämna tomt om authentik inte ska sköta driftsättningen.',
'Outpost Provider':'Utpostsleverantör',
'Outpost Providers':'Utpostsleverantörer',
'Update cached state of service connection.':'Uppdatera det cachelagrade tillståndet för tjänstanslutningen.',
'Create/update/monitor/delete the deployment of an Outpost.':'Skapa, uppdatera, övervaka eller ta bort en utposts driftsättning.',
'Ensure that all Outposts have valid Service Accounts and Tokens.':'Säkerställ att alla utposter har giltiga tjänstekonton och token.',
'Terminate session on all outposts.':'Avsluta sessionerna på alla utposter.',
'Dummy Policy':'Testpolicy',
'Dummy Policies':'Testpolicyer',
'Match events created by selected application. When left empty, all applications are matched.':'Matcha händelser som skapats av det valda programmet. Om fältet lämnas tomt matchas alla program.',
'Match events created by selected model. When left empty, all models are matched. When an app is selected, all the application\'s models are matched.':'Matcha händelser som skapats av den valda modellen. Om fältet lämnas tomt matchas alla modeller. Om ett program väljs matchas alla programmets modeller.',
'At least one criteria must be set.':'Minst ett kriterium måste anges.',
'Match created events with this action type. When left empty, all action types will be matched.':'Matcha skapade händelser med den här åtgärdstypen. Om fältet lämnas tomt matchas alla åtgärdstyper.',
'Matches Event\'s Client IP (strict matching, for network matching use an Expression Policy)':'Matchar händelsens klient-IP-adress exakt. Använd en uttryckspolicy för att matcha nätverk.',
'Action matched.':'Åtgärden matchade.',
'Client IP matched.':'Klientens IP-adress matchade.',
'App matched.':'Programmet matchade.',
'Model matched.':'Modellen matchade.',
'Password expired {days} days ago. Please update your password.':'Lösenordet gick ut för {days} dagar sedan. Uppdatera lösenordet.',
'Password has expired.':'Lösenordet har gått ut.',
'Password Expiry Policy':'Policy för lösenords giltighetstid',
'Password Expiry Policies':'Policyer för lösenords giltighetstid',
'GeoIP: client IP not found in ASN database.':'GeoIP: klientens IP-adress hittades inte i ASN-databasen.',
'Client IP is not part of an allowed autonomous system.':'Klientens IP-adress tillhör inget tillåtet autonomt system.',
'GeoIP: client IP address not found in City database.':'GeoIP: klientens IP-adress hittades inte i stadsdatabasen.',
'Client IP is not in an allowed country.':'Klientens IP-adress kommer inte från ett tillåtet land.',
'Distance from previous authentication is larger than threshold.':'Avståndet från föregående autentisering överskrider tröskelvärdet.',
'Distance is further than possible.':'Avståndet är större än vad som är möjligt.',
'GeoIP Policy':'GeoIP-policy',
'GeoIP Policies':'GeoIP-policyer',
'all, all policies must pass':'all – alla policyer måste godkännas',
'any, any policy must pass':'any – minst en policy måste godkännas',
'Negates the outcome of the policy. Messages are unaffected.':'Inverterar policyns resultat. Meddelandena påverkas inte.',
'Timeout after which Policy execution is terminated.':'Tidsgräns efter vilken körningen av policyn avbryts.',
'Either IP or Username must be checked':'IP-adress eller användarnamn måste kontrolleras',
'Failed to resolve application':'Det gick inte att hitta programmet',
'DN under which objects are accessible.':'DN under vilket objekten är åtkomliga.',
'The start for uidNumbers, this number is added to the user.pk to make sure that the numbers aren\'t too low for POSIX users. Default is 2000 to ensure that we don\'t collide with local users uidNumber':'Startvärde för uidNumber. Talet läggs till user.pk så att numren inte blir för låga för POSIX-användare. Standardvärdet är 2000 för att undvika kollision med lokala användares uidNumber.',
'The start for gidNumbers, this number is added to a number generated from the group.pk to make sure that the numbers aren\'t too low for POSIX groups. Default is 4000 to ensure that we don\'t collide with local groups or users primary groups gidNumber':'Startvärde för gidNumber. Talet läggs till ett värde som genereras från group.pk så att numren inte blir för låga för POSIX-grupper. Standardvärdet är 4000 för att undvika kollision med lokala grupper eller användares primära gruppers gidNumber.',
'LDAP Provider':'LDAP-leverantör',
'LDAP Providers':'LDAP-leverantörer',
'Search full LDAP directory':'Sök i hela LDAP-katalogen',
'Invalid Regex Pattern: {url}':'Ogiltigt reguljärt uttryck: {url}',
'Same identifier is used for all providers':'Samma identifierare används för alla leverantörer',
'Each provider has a different issuer, based on the application slug.':'Varje leverantör har en egen utfärdare som baseras på programmets slug.',
}
# Safe review observations where no wording change is needed. Some exact source strings intentionally preserve product names, enum/API values and technical identifiers.
changes=[]; reviews=[]
for i,r in enumerate(sel,561):
 src=r['source_forms'].get('other',''); tgt=r['target_forms'].get('other','')
 if src in fix and fix[src] != tgt:
  changes.append({'id':r['translation_id'],'resource_string_id':r['resource_string_id'],'source':src,'old_target_forms':r['target_forms'],'target_forms':{'other':fix[src]}})
 reviews.append({'row_number':i,'translation_id':r['translation_id'],'resource_string_id':r['resource_string_id'],'source_forms':r['source_forms'],'target_forms':r['target_forms'],'row_reviewed':True,'changed_this_project_review':src in fix and fix[src]!=tgt})
coverage={'project':'o:authentik:p:authentik','resource':'backend','locale':'sv_SE','scope':'rows 561–680 in API order','reviewed_rows':len(reviews),'rows':reviews}
(root/'line-review-coverage-backend-0561-0680.json').write_text(json.dumps(coverage,ensure_ascii=False,indent=2)+'\n')
(root/'reviewed-batch-013.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2)+'\n')
# Retrieve token without printing it.
env={}
for line in (Path.home()/'.config/l10n/transifex.env').read_text().splitlines():
 if '=' in line and not line.startswith('#'):
  k,v=line.split('=',1);env[k]=v.strip().strip('"').strip("'")
headers={'Authorization':'Bearer '+env['TRANSIFEX_TOKEN'],'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json'}
s=requests.Session(); s.headers.update(headers)
for c in changes:
 url='https://rest.api.transifex.com/resource_translations/'+c['id']
 rr=s.get(url,timeout=60);rr.raise_for_status(); attrs=rr.json()['data']['attributes']; live=attrs.get('strings') or {}
 if live != c['old_target_forms']: raise RuntimeError('Live source changed; refusing stale write '+c['id'])
 rr=s.patch(url,json={'data':{'type':'resource_translations','id':c['id'],'attributes':{'strings':c['target_forms']}}},timeout=60)
 rr.raise_for_status()
 rr=s.get(url,timeout=60);rr.raise_for_status(); attrs=rr.json()['data']['attributes']
 c['readback_forms']=attrs.get('strings') or {};c['readback_verified']=c['readback_forms']==c['target_forms'];c['reviewed_flag']=attrs.get('reviewed')
 if not c['readback_verified']: raise RuntimeError('Readback mismatch '+c['id'])
(root/'reviewed-batch-013-readback.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2)+'\n')
# Merge reviewed corrected rows into authoritative saved current-row snapshot.
byid={c['id']:c for c in changes}
for r in rows:
 if r['translation_id'] in byid:r['target_forms']=byid[r['translation_id']]['target_forms']
(root/'current-rows.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
# Update backend API translations snapshot.
trans=json.loads((root/'backend-translations.json').read_text())
for t in trans:
 tid=t['id']
 if tid in byid:t['attributes']['strings']=byid[tid]['target_forms']
(root/'backend-translations.json').write_text(json.dumps(trans,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'coverage_rows':len(reviews),'changed_and_verified':len(changes),'source_map_unmatched':sorted(set(fix)-{r['source_forms'].get('other','') for r in sel})},ensure_ascii=False))
