import json,re,requests
from pathlib import Path
import polib
D=Path(__file__).parent; rows=json.loads((D/'rows.json').read_text());t=next(x.split('=',1)[1] for x in Path.home().joinpath('.config/l10n/transifex.env').read_text().splitlines() if x.startswith('TRANSIFEX_TOKEN='));h={'Authorization':'Bearer '+t,'Accept':'application/vnd.api+json'};url='https://rest.api.transifex.com/resource_translations';params={'filter[resource]':'o:emby-for-kodi:p:emby-for-kodi:r:resources-language-resource-language-en-gb-strings-po--master','filter[language]':'l:sv'};live=[]
while url:
 q=requests.get(url,headers=h,params=params,timeout=60);q.raise_for_status();d=q.json();live+=d['data'];url=d.get('links',{}).get('next');params=None
assert len(live)==261,len(live);by={x['id']:x['attributes']['strings'].get('other','') for x in live};mismatches=[{'id':x['id'],'expected':x['target'],'actual':by.get(x['id'])} for x in rows if by.get(x['id'])!=x['target']];assert not mismatches,mismatches
(D/'live-readback-final.json').write_text(json.dumps(live,ensure_ascii=False,indent=2)+'\n')
po=polib.POFile();po.metadata={'Project-Id-Version':'Emby for Kodi','PO-Revision-Date':'2026-12-08 00:00+0100','Last-Translator':'Swedish l10n reviewers','Language-Team':'Swedish','Language':'sv','MIME-Version':'1.0','Content-Type':'text/plain; charset=UTF-8','Content-Transfer-Encoding':'8bit','Plural-Forms':'nplurals=2; plural=(n != 1);'}
for x in rows: po.append(polib.POEntry(msgctxt=x['id'],msgid=x['source'],msgstr=x['target']))
po.save(str(D/'emby-for-kodi-reviewed.sv.po'));(D/'targets-final.txt').write_text('\n'.join(x['target'] for x in rows)+'\n')
# Verify placeholder consistency for standard gettext placeholders and brace tokens.
issues=[]
for x in rows:
 a=sorted(re.findall(r'%(?:\d+\$)?[sdif]|\{[A-Za-z_][A-Za-z0-9_]*\}',x['source']));b=sorted(re.findall(r'%(?:\d+\$)?[sdif]|\{[A-Za-z_][A-Za-z0-9_]*\}',x['target']))
 if a!=b:issues.append({'id':x['id'],'source_tokens':a,'target_tokens':b})
assert not issues,issues
(D/'verification-final.json').write_text(json.dumps({'resource':'o:emby-for-kodi:p:emby-for-kodi:r:resources-language-resource-language-en-gb-strings-po--master','expected':261,'readback':len(live),'exact_matches':len(live),'mismatches':0,'updated_rows':len(json.loads((D/'changes.json').read_text())),'placeholder_mismatches':0},indent=2)+'\n')
print('API readback exact:',len(live),'placeholder validation passed')
