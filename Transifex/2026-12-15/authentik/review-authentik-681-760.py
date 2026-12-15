import json
from pathlib import Path
import requests
root=Path(__file__).parent
rows=json.loads((root/'current-rows.json').read_text()); sel=rows[680:760]
fix={
'code (Authorization Code Flow)':'Kod (auktoriseringskodflöde)',
'id_token (Implicit Flow)':'id_token (implicit flöde)',
'id_token token (Implicit Flow)':'id_token token (implicit flöde)',
'code token (Hybrid Flow)':'code token (hybridflöde)',
'code id_token (Hybrid Flow)':'code id_token (hybridflöde)',
'code id_token token (Hybrid Flow)':'code id_token token (hybridflöde)',
'HS256 (Symmetric Encryption)':'HS256 (symmetrisk kryptering)',
'RS256 (Asymmetric Encryption)':'RS256 (asymmetrisk kryptering)',
'ES256 (Asymmetric Encryption)':'ES256 (asymmetrisk kryptering)',
'Include claims in id_token':'Inkludera anspråk i id_token',
'Include User claims from scopes in the id_token, for applications that don\'t access the userinfo endpoint.':'Inkludera användaranspråk från scope-värden i id_token för program som inte anropar userinfo-ändpunkten.',
'Access codes not valid on or after current time + this value (Format: hours=1;minutes=2;seconds=3).':'Åtkomstkoder upphör att gälla efter den aktuella tiden plus detta värde (format: hours=1;minutes=2;seconds=3).',
'Tokens not valid on or after current time + this value (Format: hours=1;minutes=2;seconds=3).':'Token upphör att gälla efter den aktuella tiden plus detta värde (format: hours=1;minutes=2;seconds=3).',
'When refreshing a token, if the refresh token is valid for less than this duration, it will be renewed. When set to seconds=0, token will always be renewed. (Format: hours=1;minutes=2;seconds=3).':'När en token förnyas, förnyas uppdateringstoken om den har kortare giltighetstid än detta värde. Om seconds=0 anges förnyas token alltid (format: hours=1;minutes=2;seconds=3).',
'When a refresh token which has already been rotated is used again, revoke all refresh and access tokens issued from the same authorization. Reuse indicates that the token may have been stolen.':'Om en redan roterad uppdateringstoken används igen återkallas alla uppdaterings- och åtkomsttoken som utfärdats för samma auktorisering. Återanvändning kan tyda på att token har stulits.',
'Allow the most recently rotated refresh token to be used again for this duration without revoking its family, for clients which retry or send concurrent refresh requests. Only applies when revoking the family on reuse is enabled. (Format: hours=1;minutes=2;seconds=3).':'Tillåt att den senast roterade uppdateringstoken används igen under den här tiden utan att dess tokenfamilj återkallas. Detta gäller klienter som försöker igen eller skickar samtidiga förnyelseförfrågningar. Alternativet gäller bara om återkallelse av tokenfamiljen vid återanvändning är aktiverad (format: hours=1;minutes=2;seconds=3).',
'Configure what data should be used as unique User Identifier. For most cases, the default should be fine.':'Ange vilka data som ska användas som unik användaridentifierare. Standardvärdet passar i de flesta fall.',
'Configure how the issuer field of the ID Token should be filled.':'Ange hur utfärdarfältet i ID-token ska fyllas i.',
'Key used to sign the tokens.':'Nyckel som används för att signera token.',
'Key used to encrypt the tokens. When set, tokens will be encrypted and returned as JWEs.':'Nyckel som används för att kryptera token. Om den anges krypteras token och returneras som JWE-token.',
'Any JWT signed by the JWK of the selected source can be used to authenticate.':'Alla JWT-token som signerats med JWK-nyckeln från den valda källan kan användas för autentisering.',
'OAuth2 Provider JWT Federation Source':'JWT-federationskälla för OAuth2-leverantör',
'OAuth2 Provider JWT Federation Sources':'JWT-federationskällor för OAuth2-leverantörer',
'OAuth2 Provider JWT Federation Provider':'JWT-federationsleverantör för OAuth2-leverantör',
'OAuth2 Provider JWT Federation Providers':'JWT-federationsleverantörer för OAuth2-leverantörer',
'Scopes':'Scope-värden',
'Code Challenge':'Kodutmaning',
'Code Challenge Method':'Metod för kodutmaning',
'DPoP JWK Thumbprint':'DPoP-avtryck för JWK-nyckel',
'OAuth2 Access Tokens':'OAuth2-åtkomsttoken',
'OAuth2 Refresh Tokens':'OAuth2-uppdateringstoken',
'OAuth2 Session Logins':'OAuth2-sessionsinloggningar',
'Provider':'Leverantör',
'Group to assign to automatically created applications.':'Grupp som ska tilldelas automatiskt skapade program.',
'Override authorization flow':'Åsidosätt auktoriseringsflödet',
'Authorization flow applied to dynamically registered clients.':'Auktoriseringsflöde som används för dynamiskt registrerade klienter.',
'Override invalidation flow':'Åsidosätt ogiltigförklaringsflödet',
'Override property mappings':'Åsidosätt egenskapsmappningarna',
'Scope mappings applied to dynamically registered clients.':'Scope-mappningar som används för dynamiskt registrerade klienter.',
'Access token validity':'Åtkomsttokenens giltighetstid',
'Maximum access token validity for registered clients (Format: hours=1;minutes=2;seconds=3).':'Längsta tillåtna giltighetstid för åtkomsttoken för registrerade klienter (format: hours=1;minutes=2;seconds=3).',
'Refresh token validity':'Uppdateringstokenens giltighetstid',
'Maximum refresh token validity for registered clients (Format: hours=1;minutes=2;seconds=3).':'Längsta tillåtna giltighetstid för uppdateringstoken för registrerade klienter (format: hours=1;minutes=2;seconds=3).',
'Allowed grant types':'Tillåtna auktoriseringstyper',
}
changes=[]; review=[]
for i,r in enumerate(sel,681):
 src=r['source_forms'].get('other',''); tgt=r['target_forms'].get('other','')
 if src in fix and fix[src]!=tgt: changes.append({'id':r['translation_id'],'resource_string_id':r['resource_string_id'],'source':src,'old_target_forms':r['target_forms'],'target_forms':{'other':fix[src]}})
 review.append({'row_number':i,'translation_id':r['translation_id'],'resource_string_id':r['resource_string_id'],'source_forms':r['source_forms'],'target_forms':r['target_forms'],'row_reviewed':True,'changed_this_project_review':src in fix and fix[src]!=tgt})
(root/'line-review-coverage-backend-0681-0760.json').write_text(json.dumps({'project':'o:authentik:p:authentik','resource':'backend','locale':'sv_SE','scope':'rows 681–760 in API order','reviewed_rows':len(review),'rows':review},ensure_ascii=False,indent=2)+'\n')
(root/'reviewed-batch-014.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2)+'\n')
env={}
for line in (Path.home()/'.config/l10n/transifex.env').read_text().splitlines():
 if '=' in line and not line.startswith('#'):
  k,v=line.split('=',1);env[k]=v.strip().strip('"').strip("'")
s=requests.Session();s.headers.update({'Authorization':'Bearer '+env['TRANSIFEX_TOKEN'],'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json'})
for c in changes:
 url='https://rest.api.transifex.com/resource_translations/'+c['id'];r=s.get(url,timeout=60);r.raise_for_status();live=r.json()['data']['attributes'].get('strings') or {}
 if live!=c['old_target_forms']:raise RuntimeError('Live value changed '+c['id'])
 r=s.patch(url,json={'data':{'type':'resource_translations','id':c['id'],'attributes':{'strings':c['target_forms']}}},timeout=60);r.raise_for_status()
 r=s.get(url,timeout=60);r.raise_for_status();a=r.json()['data']['attributes'];c['readback_forms']=a.get('strings') or {};c['readback_verified']=c['readback_forms']==c['target_forms'];c['reviewed_flag']=a.get('reviewed')
 if not c['readback_verified']:raise RuntimeError('Readback mismatch '+c['id'])
(root/'reviewed-batch-014-readback.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2)+'\n')
byid={c['id']:c for c in changes}
for r in rows:
 if r['translation_id'] in byid:r['target_forms']=byid[r['translation_id']]['target_forms']
(root/'current-rows.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
trans=json.loads((root/'backend-translations.json').read_text())
for t in trans:
 if t['id'] in byid:t['attributes']['strings']=byid[t['id']]['target_forms']
(root/'backend-translations.json').write_text(json.dumps(trans,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'coverage_rows':len(review),'changed_and_verified':len(changes),'source_map_unmatched':sorted(set(fix)-{r['source_forms'].get('other','') for r in sel})},ensure_ascii=False))
