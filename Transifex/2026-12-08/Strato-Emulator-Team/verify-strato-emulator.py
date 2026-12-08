import json,re,requests
from pathlib import Path
import polib
D=Path(__file__).parent;rows=json.loads((D/'rows.json').read_text());t=next(x.split('=',1)[1] for x in Path.home().joinpath('.config/l10n/transifex.env').read_text().splitlines() if x.startswith('TRANSIFEX_TOKEN='));h={'Authorization':'Bearer '+t,'Accept':'application/vnd.api+json'};rid='o:strato-translation-team:p:strato-emulator:r:c508ebe996774c9e9c123b1120872640';url='https://rest.api.transifex.com/resource_translations';params={'filter[resource]':rid,'filter[language]':'l:sv'};live=[]
while url:
 q=requests.get(url,headers=h,params=params,timeout=60);q.raise_for_status();d=q.json();live+=d['data'];url=d.get('links',{}).get('next');params=None
assert len(live)==289,len(live);by={x['id']:x for x in live};mismatch=[]
for x in rows:
 y=by.get(x['id']);actual=y['attributes']['strings'].get('other','') if y else None
 if actual!=x['target']:mismatch.append({'id':x['id'],'expected':x['target'],'actual':actual})
 if x['reviewed'] or x['finalized']:
  assert y['attributes']['finalized'] and y['attributes']['reviewed'],('protected status changed',x['id'])
assert not mismatch,mismatch
(D/'live-readback-final.json').write_text(json.dumps(live,ensure_ascii=False,indent=2)+'\n')
po=polib.POFile();po.metadata={'Project-Id-Version':'Strato Emulator','PO-Revision-Date':'2026-12-08 00:00+0100','Last-Translator':'Swedish l10n reviewers','Language-Team':'Swedish','Language':'sv','MIME-Version':'1.0','Content-Type':'text/plain; charset=UTF-8','Content-Transfer-Encoding':'8bit','Plural-Forms':'nplurals=2; plural=(n != 1);'}
for x in rows:po.append(polib.POEntry(msgctxt=x['id'],msgid=x['source'],msgstr=x['target']))
po.save(str(D/'strato-emulator-reviewed.sv.po'));(D/'targets-final.txt').write_text('\n'.join(x['target'] for x in rows)+'\n')
# Preserve placeholders and HTML tags, excluding literal product/version code samples.
problems=[]
for x in rows:
 a=sorted(re.findall(r'%\d+\$[sdif]|\{[A-Za-z_][A-Za-z0-9_]*\}',x['source']));b=sorted(re.findall(r'%\d+\$[sdif]|\{[A-Za-z_][A-Za-z0-9_]*\}',x['target']))
 if a!=b:problems.append((x['source'],a,b))
 for tag in ['b','i']:
  if x['source'].count('<'+tag+'>')!=x['target'].count('<'+tag+'>') or x['source'].count('</'+tag+'>')!=x['target'].count('</'+tag+'>'):problems.append((x['source'],'markup '+tag))
assert not problems,problems
(D/'verification-final.json').write_text(json.dumps({'resource':rid,'expected':289,'readback':len(live),'exact_matches':len(live),'mismatches':0,'reviewed_or_finalized_preserved':sum(x['reviewed'] or x['finalized'] for x in rows),'updated_translation_texts':sum('target_before' in x for x in rows),'placeholder_and_markup_mismatches':0},indent=2)+'\n')
print('API readback exact',len(live),'protected rows retained',sum(x['reviewed'] or x['finalized'] for x in rows),'changed',sum('target_before' in x for x in rows))
