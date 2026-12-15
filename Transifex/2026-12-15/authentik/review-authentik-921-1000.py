import json
from pathlib import Path
import requests
root=Path(__file__).parent;rows=json.loads((root/'current-rows.json').read_text());sel=rows[920:1000]
fix={
'Initial Permissions Permission':'Behörighet för inledande behörigheter',
'Create a Key which can be used to restore access to authentik.':'Skapa en nyckel som kan användas för att återställa åtkomsten till authentik.',
'Used recovery-link to authenticate.':'Använde återställningslänken för att autentisera sig.',
'Kerberos realm':'Kerberos-sfär',
'Custom krb5.conf to use. Uses the system one by default':'Anpassad krb5.conf-fil. Systemets fil används som standard.',
'KAdmin server type':'Typ av KAdmin-server',
'Principal to authenticate to kadmin for sync.':'Principal för autentisering mot kadmin vid synkronisering.',
'Password to authenticate to kadmin for sync':'Lösenord för autentisering mot kadmin vid synkronisering',
'Credentials cache to authenticate to kadmin for sync. Must be in the form TYPE:residual':'Autentiseringscache för kadmin-synkronisering. Måste ha formatet TYPE:residual.',
'SPNEGO keytab base64-encoded or path to keytab in the form FILE:path':'SPNEGO-nyckelfliken ska vara base64-kodad eller anges med sökvägen FILE:path.',
'Credential cache to use for SPNEGO in form type:residual':'Autentiseringscache för SPNEGO med formatet type:residual.',
'If enabled, the authentik-stored password will be updated upon login with the Kerberos password backend':'När alternativet är aktiverat uppdateras lösenordet som lagras i authentik vid inloggning via Kerberos-lösenordsbackend.',
'Sync Kerberos source.':'Synkronisera Kerberos-källan.',
'SASL EXTERNAL requires a client certificate with a private key.':'SASL EXTERNAL kräver ett klientcertifikat med en privat nyckel.',
'SASL EXTERNAL requires ldap:// with StartTLS or ldaps:// without StartTLS.':'SASL EXTERNAL kräver ldap:// med StartTLS eller ldaps:// utan StartTLS.',
'Simple or anonymous bind':'Enkel eller anonym bindning',
'Optionally verify the LDAP Server\'s Certificate against the CA Chain in this keypair.':'Verifiera vid behov LDAP-serverns certifikat mot CA-kedjan i det här nyckelparet.',
'Client certificate to authenticate against the LDAP Server\'s Certificate.':'Klientcertifikat som används för autentisering mot LDAP-servern.',
'Authentication method used for LDAP synchronization and writeback.':'Autentiseringsmetod för LDAP-synkronisering och återföring av ändringar.',
'Prepended to Base DN for User-queries.':'Läggs till före bas-DN vid användarsökningar.',
'Addition User DN':'Tillägg för användar-DN',
'Prepended to Base DN for Group-queries.':'Läggs till före bas-DN vid gruppsökningar.',
'Addition Group DN':'Tillägg för grupp-DN',
'Consider Objects matching this filter to be Users.':'Betrakta objekt som matchar det här filtret som användare.',
'Field which contains members of a group.':'Fält som innehåller gruppens medlemmar.',
'Consider Objects matching this filter to be Groups.':'Betrakta objekt som matchar det här filtret som grupper.',
'Field which contains a unique Identifier.':'Fält som innehåller en unik identifierare.',
'Sync group parentage/hierarchy from LDAP directories.':'Synkronisera gruppers överordning och hierarki från LDAP-kataloger.',
'Internal host SSL Validation':'SSL-validering av intern värd',
}
changes=[];review=[]
for i,r in enumerate(sel,921):
 src=r['source_forms'].get('other','');tgt=r['target_forms'].get('other','')
 if src in fix and fix[src]!=tgt:changes.append({'id':r['translation_id'],'resource_string_id':r['resource_string_id'],'source':src,'old_target_forms':r['target_forms'],'target_forms':{'other':fix[src]}})
 review.append({'row_number':i,'translation_id':r['translation_id'],'resource_string_id':r['resource_string_id'],'source_forms':r['source_forms'],'target_forms':r['target_forms'],'row_reviewed':True,'changed_this_project_review':src in fix and fix[src]!=tgt})
(root/'line-review-coverage-backend-0921-1000.json').write_text(json.dumps({'project':'o:authentik:p:authentik','resource':'backend','locale':'sv_SE','scope':'rows 921–1000 in API order','reviewed_rows':len(review),'rows':review},ensure_ascii=False,indent=2)+'\n')
(root/'reviewed-batch-018.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2)+'\n')
env={}
for line in (Path.home()/'.config/l10n/transifex.env').read_text().splitlines():
 if '=' in line and not line.startswith('#'):
  k,v=line.split('=',1);env[k]=v.strip().strip('"').strip("'")
s=requests.Session();s.headers.update({'Authorization':'Bearer '+env['TRANSIFEX_TOKEN'],'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json'})
for c in changes:
 u='https://rest.api.transifex.com/resource_translations/'+c['id'];q=s.get(u,timeout=60);q.raise_for_status();v=q.json()['data']['attributes'].get('strings')or{}
 if v!=c['old_target_forms']:raise RuntimeError('live value changed '+c['id'])
 q=s.patch(u,json={'data':{'type':'resource_translations','id':c['id'],'attributes':{'strings':c['target_forms']}}},timeout=60);q.raise_for_status()
 q=s.get(u,timeout=60);q.raise_for_status();a=q.json()['data']['attributes'];c['readback_forms']=a.get('strings')or{};c['readback_verified']=c['readback_forms']==c['target_forms'];c['reviewed_flag']=a.get('reviewed')
 if not c['readback_verified']:raise RuntimeError('readback mismatch '+c['id'])
(root/'reviewed-batch-018-readback.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2)+'\n')
byid={c['id']:c for c in changes}
for r in rows:
 if r['translation_id'] in byid:r['target_forms']=byid[r['translation_id']]['target_forms']
(root/'current-rows.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
for name in ['backend-translations.json','frontend-translations.json']:
 f=root/name;arr=json.loads(f.read_text())
 for t in arr:
  if t['id'] in byid:t['attributes']['strings']=byid[t['id']]['target_forms']
 f.write_text(json.dumps(arr,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'coverage':len(review),'changes':len(changes),'unmatched':sorted(set(fix)-{r['source_forms'].get('other','') for r in sel})},ensure_ascii=False))
