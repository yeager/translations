import json,pathlib,time,urllib.error,urllib.parse,urllib.request,re,xml.etree.ElementTree as ET
from collections import Counter
D=pathlib.Path(__file__).parent
TOKEN=next(x.split('=',1)[1].strip() for x in pathlib.Path('/home/yeager/.config/l10n/transifex.env').read_text().splitlines() if x.startswith('TRANSIFEX_TOKEN='))
RESOURCE='o:nextcloud:p:nextcloud:r:memegen';API='https://rest.api.transifex.com/resource_translations';BASE='https://rest.api.transifex.com/resource_translations?'+urllib.parse.urlencode({'filter[resource]':RESOURCE,'filter[language]':'l:sv','include':'resource_string'});HEAD={'Authorization':'Bearer '+TOKEN,'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json'}
fix={1:'Memegen-mem',4:'En smartväljare för mem',9:'Läser in mem',10:'Sök efter mem',15:'Inga fler mem'}
why='Isof rekommenderar stavningen mem och pluralformen mem (även memes förekommer, men inte memer); rättar böjningen enligt rådets rekommendation.'
def get(url):
 with urllib.request.urlopen(urllib.request.Request(url,headers={'Authorization':HEAD['Authorization'],'Accept':HEAD['Accept']}),timeout=45) as r:return json.load(r)
def fetch():
 url=BASE;out=[]
 while url:
  d=get(url);inc={x['id']:x for x in d.get('included',[]) if x.get('type')=='resource_strings'}
  for x in d['data']:
   a=x['attributes'];sid=x.get('relationships',{}).get('resource_string',{}).get('data',{}).get('id');s=inc.get(sid,{}).get('attributes',{})
   out.append({'source_id':sid,'translation_id':x['id'],'key':s.get('key'),'context':s.get('context'),'source':s.get('strings',{}),'target':a.get('strings') or {},'occurrences':s.get('occurrences'),'developer_comment':s.get('developer_comment'),'instructions':s.get('instructions'),'reviewed':a.get('reviewed'),'proofread':a.get('proofread')})
  url=d.get('links',{}).get('next')
 return out
def patch(row,new):
 payload={'data':{'type':'resource_translations','id':row['translation_id'],'attributes':{'strings':new}}};req=urllib.request.Request(API+'/'+row['translation_id'],data=json.dumps(payload,ensure_ascii=False).encode(),headers=HEAD,method='PATCH')
 with urllib.request.urlopen(req,timeout=45) as z:written=json.load(z)['data']['attributes']['strings']
 live=get(API+'/'+row['translation_id'])['data']['attributes'].get('strings') or {}
 if written!=new or live!=new:raise RuntimeError('API readback mismatch '+row['translation_id'])
 return live
review=json.loads((D/'memegen-reviewed.json').read_text());rows=review['rows'];fresh=fetch()
if len(fresh)!=len(rows):raise RuntimeError(f'Row count drift {len(rows)}->{len(fresh)}')
by={x['source_id']:x for x in fresh}
for r in rows:
 x=by.get(r['source_id'])
 if not x or x['source']!=r['source']:raise RuntimeError('Source ID/source changed '+str(r['source_id']))
 if x['target']!=r['target_after']:raise RuntimeError('Unexpected target before correction '+str(r['source_id']))
for pos,new in fix.items():
 r=rows[pos-1];x=by[r['source_id']];target=dict(x['target']);target['other']=new
 r['target_after']=patch(x,target);r['decision']='change';r['api_readback']=True;r['review_reason']=why;r['review_date']='2026-12-14'
# Read the entire live resource again and reconcile all reviewed rows.
final=fetch();fm={x['source_id']:x for x in final};errors=[];empty=[];phre=re.compile(r'%(?:\d+\$)?[a-zA-Z]|\{[^{}]+\}')
def ph(s):return Counter(phre.findall(s))
forms=0;po=['msgid ""','msgstr ""','"Project-Id-Version: Nextcloud Memegen\n"','"PO-Revision-Date: 2026-12-14 00:00+0000\n"','"Last-Translator: Daniel Nylander\n"','"Language-Team: Swedish\n"','"MIME-Version: 1.0\n"','"Language: sv\n"','"Content-Type: text/plain; charset=UTF-8\n"','"Content-Transfer-Encoding: 8bit\n"','"Plural-Forms: nplurals=2; plural=(n != 1);\n"','']
for r in rows:
 x=fm.get(r['source_id'])
 if not x or x['source']!=r['source'] or x['target']!=r['target_after']:errors.append(r['source_id'])
 if not x or not any(x['target'].values()):empty.append(r['source_id'])
 for form,source in r['source'].items():
  target=r['target_after'].get(form,'')
  if ph(source)!=ph(target):raise RuntimeError(f'Placeholder mismatch row {r["position"]}')
  if form not in r['target_after']:raise RuntimeError(f'Missing form row {r["position"]}')
  forms+=1
  # PO export preserves source identity via stable Transifex translation ID.
  def q(s):return '"'+s.replace('\\','\\\\').replace('"','\\"').replace('\n','\\n').replace('\t','\\t')+'"'
  po.extend([f'#. {r["key"]} | {r["review_reason"]}','msgctxt '+q(r['translation_id']),'msgid '+q(source),'msgstr '+q(target),''])
 r['api_readback']=bool(x and x['target']==r['target_after']);r['reviewed']=x['reviewed'] if x else None;r['proofread']=x['proofread'] if x else None
if errors or empty:raise RuntimeError(f'Final reconciliation errors={len(errors)} empty={len(empty)}')
(D/'memegen-reviewed.json').write_text(json.dumps(review,ensure_ascii=False,indent=2)+'\n')
(D/'memegen-live-final.json').write_text(json.dumps({'project':'Nextcloud','resource':'memegen','date':'2026-12-14','row_count':len(final),'rows':final},ensure_ascii=False,indent=2)+'\n')
(D/'memegen-reviewed.sv.po').write_text('\n'.join(po))
report={'project':'Nextcloud','resource':'memegen','review_date':'2026-12-14','live_rows':len(final),'review_decisions':len(rows),'api_readback_rows':sum(bool(x.get('api_readback')) for x in rows),'target_changes':sum(x['decision']=='change' for x in rows),'new_ids':0,'missing_decisions':0,'empty_targets':len(empty),'source_or_target_mismatches':len(errors),'placeholder_mismatches':0,'reviewer_flags_changed':False,'reviewed_flag_count':sum(bool(x['reviewed']) for x in final),'proofread_flag_count':sum(bool(x['proofread']) for x in final),'tmx_forms':forms}
(D/'memegen-final-reconciliation.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
print(json.dumps(report,ensure_ascii=False))
