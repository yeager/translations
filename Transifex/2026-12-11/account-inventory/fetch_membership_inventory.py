import json
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import requests

D=Path(__file__).parent
TOKEN_FILE=Path.home()/'.config/l10n/transifex.env'
TOKEN=next(line.split('=',1)[1].strip() for line in TOKEN_FILE.read_text().splitlines() if line.startswith('TRANSIFEX_TOKEN='))
HEADERS={'Authorization':'Bearer '+TOKEN,'Accept':'application/vnd.api+json'}
BASE='https://rest.api.transifex.com/'
USER='u:yeager'
LANG='l:sv'

def get_all(endpoint, params=None):
    url=BASE+endpoint; results=[]; query=params
    while url:
        response=requests.get(url,headers=HEADERS,params=query,timeout=60)
        response.raise_for_status(); page=response.json()
        results.extend(page.get('data',[])); url=page.get('links',{}).get('next'); query=None
    return results

orgs=get_all('organizations')
def memberships_for(org):
    return org['id'],get_all('team_memberships',{'filter[organization]':org['id'],'filter[user]':USER,'filter[language]':LANG,'include':'user'})
with ThreadPoolExecutor(max_workers=5) as pool:
    membership_results=list(pool.map(memberships_for,orgs))
mem_by_org={k:v for k,v in membership_results}
relevant=[o for o in orgs if mem_by_org[o['id']]]
def projects_for(org):
    return org['id'],get_all('projects',{'filter[organization]':org['id']})
with ThreadPoolExecutor(max_workers=5) as pool:
    project_results=list(pool.map(projects_for,relevant))
proj_by_org={k:v for k,v in project_results}
projects=[];unmatched=[]
for org in relevant:
    oid=org['id']; memberships=mem_by_org[oid]; team_roles={}
    for m in memberships:
        team=m.get('relationships',{}).get('team',{}).get('data',{}).get('id')
        if team: team_roles.setdefault(team,[]).append({'role':m.get('attributes',{}).get('role'),'membership_id':m['id']})
    matched=set()
    for project in proj_by_org[oid]:
        team=project.get('relationships',{}).get('team',{}).get('data',{}).get('id')
        if team in team_roles:
            matched.add(team)
            a=project.get('attributes',{})
            projects.append({'project_id':project['id'],'name':a.get('name'),'slug':a.get('slug'),'organization_id':oid,'organization_name':org.get('attributes',{}).get('name'),'team_id':team,'memberships':team_roles[team],'archived':a.get('archived',False),'private':a.get('private',False),'repository_url':a.get('repository_url'),'homepage_url':a.get('homepage_url')})
    for team,roles in team_roles.items():
        if team not in matched: unmatched.append({'organization_id':oid,'organization_name':org.get('attributes',{}).get('name'),'team_id':team,'memberships':roles})
projects.sort(key=lambda x:(x['organization_name'] or '',x['name'] or ''))
result={'user_id':USER,'language':LANG,'organizations_available':len(orgs),'organizations_with_swedish_membership':len(relevant),'membership_records':sum(map(len,mem_by_org.values())),'matched_projects':len(projects),'projects':projects,'unmatched_teams':unmatched,'memberships':[{**o,'memberships':mem_by_org[o['id']]} for o in relevant]}
(D/'membership-inventory.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({k:result[k] for k in ['user_id','language','organizations_available','organizations_with_swedish_membership','membership_records','matched_projects','unmatched_teams']},ensure_ascii=False))
for p in projects: print(p['project_id'],p['name'],'|',','.join(sorted({x['role'] for x in p['memberships']})))
