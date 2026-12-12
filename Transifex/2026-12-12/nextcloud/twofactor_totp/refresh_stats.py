import requests,json
from pathlib import Path
T=next(x.split('=',1)[1].strip() for x in Path.home().joinpath('.config/l10n/transifex.env').read_text().splitlines() if x.startswith('TRANSIFEX_TOKEN='));s=requests.Session();s.headers.update({'Authorization':'Bearer '+T,'Accept':'application/vnd.api+json'})
u='https://rest.api.transifex.com/resource_language_stats'; p={'filter[project]':'o:nextcloud:p:nextcloud','filter[language]':'l:sv'}; rows=[]
while u:
 r=s.get(u,params=p,timeout=60);r.raise_for_status(); d=r.json(); rows+=d['data'];u=d.get('links',{}).get('next');p=None
root=Path('/home/yeager/Dokument/ChatGPT/Github/translations/Transifex/2026-12-12/nextcloud')
(root/'core-project-live-stats-2026-12-12.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
(root/'twofactor_totp/api-resource-stats.json').write_text(json.dumps([x for x in rows if x['id'].endswith(':twofactor_totp:l:sv')],ensure_ascii=False,indent=2)+'\n')
for k in ['total_strings','translated_strings','untranslated_strings','reviewed_strings']:
 print(k,sum(x['attributes'][k] for x in rows))
print('resources',len(rows))
