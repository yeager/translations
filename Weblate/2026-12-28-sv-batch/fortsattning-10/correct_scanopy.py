import requests,json,pathlib,time
from auth import token
D=pathlib.Path(__file__).parent
s=requests.Session();s.headers['Authorization']='Token '+token()
u='https://hosted.weblate.org/api/translations/scanopy/scanopy/sv/'
r=s.get(u+'file/',timeout=60);r.raise_for_status();live=r.json()
new=json.loads((D/'scanopy-reviewed.json').read_text())
old={'meta_device_types_AudioEncoder_description':'Kodrar ljud för strömning','meta_device_types_VideoEncoder_description':'Kodrar video för strömning','topology_noSiteAccess':'Du saknar åtkomst till alla platser. Be en administratör lägga till dig på en plats.','meta_license_problems_plan_has_no_key_description':'Organisationens abonnemang saknar licensnyckel, så servern är skrivskyddad. Välj ett {plans} i Scanopy Cloud och starta sedan om servern.'}
assert all(live.get(k)==v for k,v in old.items()),{k:live.get(k) for k,v in old.items() if live.get(k)!=v}
patch={k:new[k] for k in old}
p=D/'scanopy-corrections.json';p.write_text(json.dumps(patch,ensure_ascii=False,indent=2))
time.sleep(2)
with p.open('rb') as f:r=s.post(u+'file/',files={'file':('sv.json',f,'application/json')},data={'method':'translate','conflicts':'replace-translated'},timeout=120)
r.raise_for_status();print(r.json());time.sleep(2)
r=s.get(u+'file/',timeout=60);r.raise_for_status();assert all(r.json().get(k)==v for k,v in patch.items())
