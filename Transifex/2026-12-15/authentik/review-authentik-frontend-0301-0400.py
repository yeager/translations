import json
from pathlib import Path
import requests
root=Path(__file__).parent;rows=json.loads((root/'current-rows.json').read_text());sel=rows[1712:1812]
fix={
'No bound policies.':'Inga kopplade policyer.',
'No policies are currently bound to this object.':'Inga policyer är kopplade till det här objektet.',
'Bind policy/group/user':'Koppla policy/grupp/användare',
'Configure Policy Bindings':'Konfigurera policykopplingar',
'Pass':'Godkänns',
'Don\'t Pass':'Godkänns inte',
'Negates the outcome of the binding. Messages are unaffected.':'Inverterar kopplingens resultat. Meddelandena påverkas inte.',
'Cached binding':'Cachelagrad koppling',
'Flow is executed and session is cached in memory. Flow is executed when session expires':'Flödet körs och sessionen cachelagras i minnet. Flödet körs igen när sessionen upphör.',
'Direct binding':'Direkt koppling',
'Always execute the configured bind flow to authenticate the user':'Kör alltid det konfigurerade kopplingsflödet för att autentisera användaren.',
'Cached querying':'Cachelagrade frågor',
'The outpost holds all users and groups in-memory and will refresh every 5 Minutes':'Utposten lagrar alla användare och grupper i minnet och uppdaterar uppgifterna var femte minut.',
'Direct querying':'Direkta frågor',
'Always returns the latest data, but slower than cached querying':'Returnerar alltid de senaste uppgifterna, men är långsammare än cachelagrade frågor.',
'The start for uidNumbers, this number is added to the user.Pk to make sure that the numbers aren\'t too low for POSIX users. Default is 2000 to ensure that we don\'t collide with local users uidNumber':'Startvärde för uidNumber. Talet läggs till user.Pk så att numren inte blir för låga för POSIX-användare. Standardvärdet är 2000 för att undvika kollision med lokala användares uidNumber.',
'The start for gidNumbers, this number is added to a number generated from the group.Pk to make sure that the numbers aren\'t too low for POSIX groups. Default is 4000 to ensure that we don\'t collide with local groups or users primary groups gidNumber':'Startvärde för gidNumber. Talet läggs till ett värde som genereras från group.Pk så att numren inte blir för låga för POSIX-grupper. Standardvärdet är 4000 för att undvika kollision med lokala grupper eller användares primära gruppers gidNumber.',
'Configure how the outpost queries the core authentik server\'s users.':'Konfigurera hur utposten hämtar användare från authentiks centrala server.',
'LDAP DN under which bind requests and search requests can be made.':'LDAP-DN under vilket bindnings- och sökbegäranden kan göras.',
'Based on the User\'s hashed ID':'Baserat på användarens hashade ID',
'Based on the User\'s ID':'Baserat på användarens ID',
'Selected options':'Valda alternativ',
'Unenrollment':'Avregistrering',
}
changes=[];review=[]
for i,r in enumerate(sel,301):
 src=r['source_forms'].get('other','');tgt=r['target_forms'].get('other','')
 if src in fix and fix[src]!=tgt:changes.append({'id':r['translation_id'],'resource_string_id':r['resource_string_id'],'source':src,'old_target_forms':r['target_forms'],'target_forms':{'other':fix[src]}})
 review.append({'row_number':i,'translation_id':r['translation_id'],'resource_string_id':r['resource_string_id'],'source_forms':r['source_forms'],'target_forms':r['target_forms'],'row_reviewed':True,'changed_this_project_review':src in fix and fix[src]!=tgt})
(root/'line-review-coverage-frontend-0301-0400.json').write_text(json.dumps({'project':'o:authentik:p:authentik','resource':'frontend','locale':'sv_SE','scope':'rows 301–400 in API order','reviewed_rows':len(review),'rows':review},ensure_ascii=False,indent=2)+'\n')
(root/'reviewed-frontend-batch-004.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2)+'\n')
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
(root/'reviewed-frontend-batch-004-readback.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2)+'\n')
byid={c['id']:c for c in changes}
for r in rows:
 if r['translation_id'] in byid:r['target_forms']=byid[r['translation_id']]['target_forms']
(root/'current-rows.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
f=root/'frontend-translations.json';arr=json.loads(f.read_text())
for t in arr:
 if t['id'] in byid:t['attributes']['strings']=byid[t['id']]['target_forms']
f.write_text(json.dumps(arr,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'coverage':len(review),'changes':len(changes),'unmatched':sorted(set(fix)-{r['source_forms'].get('other','') for r in sel})},ensure_ascii=False))
