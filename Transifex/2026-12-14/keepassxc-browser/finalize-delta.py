import json,csv,subprocess,requests
from pathlib import Path
import polib
D=Path(__file__).parent
p=json.loads((D/'live-snapshot.json').read_text())[0]
fixes=json.loads((D/'review-delta.json').read_text())
t=next(x.split('=',1)[1].strip().strip('"').strip("'") for x in (Path.home()/'.config/l10n/transifex.env').read_text().splitlines() if x.startswith('TRANSIFEX_TOKEN='));s=requests.Session();s.headers.update({'Authorization':'Bearer '+t,'Accept':'application/vnd.api+json'})
def getall(url,params=None):
 out=[]
 while url:
  r=s.get(url,params=params,timeout=60);r.raise_for_status(); d=r.json();out+=d['data'];url=d.get('links',{}).get('next');params=None
 return out
sources=getall('https://rest.api.transifex.com/resource_strings',{'filter[resource]':p['resource']['id']});targets=getall('https://rest.api.transifex.com/resource_translations',{'filter[resource]':p['resource']['id'],'filter[language]':'l:sv'});tm={x['relationships']['resource_string']['data']['id']:x for x in targets}
rows=[]
for src in sources:
 a=src['attributes'];tr=tm.get(src['id']);v=(tr or {}).get('attributes',{}).get('strings') or {}; rows.append({'id':src['id'],'key':a['key'],'source':(a.get('strings')or{}).get('other',''),'comment':a.get('developer_comment'),'target_id':(tr or {}).get('id'),'target':v.get('other',''),'reviewed':(tr or {}).get('attributes',{}).get('reviewed')})
(D/'final-snapshot.json').write_text(json.dumps({'resource':p['resource'],'sources':sources,'translations':targets,'rows':rows},ensure_ascii=False,indent=2))
bykey={x['key']:x for x in rows};out=[]
for f in fixes:
 r=bykey[f['key']];out.append({**f,'actual':r['target'],'match':r['target']==f['target']})
if not all(x['match'] for x in out): raise SystemExit('readback mismatch')
(D/'final-readback.json').write_text(json.dumps(out,ensure_ascii=False,indent=2))
po=polib.POFile();po.metadata={'Project-Id-Version':'KeePassXC-Browser','Report-Msgid-Bugs-To':'https://github.com/keepassxreboot/keepassxc-browser/issues','PO-Revision-Date':'2026-12-14 00:00+0100','Language-Team':'Swedish','Language':'sv_SE','MIME-Version':'1.0','Content-Type':'text/plain; charset=UTF-8','Content-Transfer-Encoding':'8bit','Plural-Forms':'nplurals=2; plural=(n != 1);'}
for f in fixes:
 po.append(polib.POEntry(msgctxt=f['key'],msgid=f['source'],msgstr=f['target'],comment=f['reason']))
po.save(str(D/'delta-reviewed.po'))
res=subprocess.run(['msgfmt','--check','-o','/dev/null',str(D/'delta-reviewed.po')],capture_output=True,text=True);res.check_returncode();(D/'msgfmt-check.txt').write_text('msgfmt --check: OK\n'+res.stdout+res.stderr)
res=subprocess.run(['l10n-lint','--language','sv',str(D/'delta-reviewed.po')],capture_output=True,text=True);(D/'l10n-lint.txt').write_text(res.stdout+res.stderr);res.check_returncode()
with (D/'row-review-delta.tsv').open('w',encoding='utf-8',newline='') as f:
 w=csv.writer(f,delimiter='\t');w.writerow(['source key','source English','previous Swedish','reviewed Swedish','decision','comment'])
 for x in fixes:w.writerow([x['key'],x['source'],x['previous'],x['target'],'updated',x['reason']])
(D/'README.md').write_text('''# KeePassXC-Browser Swedish review update — 2026-12-14\n\nThe full 750-row review was completed on 2026-12-08 and its evidence is preserved in `prior-review-2026-12-08/`. No rows from that audit were re-reviewed here. The current Transifex resource contains two new source strings and one changed source string since that audit. All three were reviewed, updated, submitted and read back successfully.\n\n- `messages.json`: 378 rows; prior audit had 376. Two new strings filled. One changed source string was translated to match the new source.\n- `messages.json_1`: 374 rows; no source or translation changes since the prior audit.\n- `final-readback.json` and `final-snapshot.json` contain API evidence. Transifex still does not grant reviewer flags to this role.\n- QA of the three changed entries: `msgfmt --check` passed; `l10n-lint` summary is recorded in `l10n-lint.txt`.\n- `row-review-delta.tsv` records the new/changed entries.\n''')
print('full counts',len(rows),'untranslated',sum(not (x['target']or'').strip() for x in rows),'review delta',len(out))
print(res.stdout.splitlines()[-1] if res.stdout else '')
