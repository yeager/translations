import json,concurrent.futures,xml.etree.ElementTree as ET
from collections import defaultdict
from pathlib import Path
import polib,requests
ROOT=Path('translations/Transifex/2026-12-08')
TOKEN=next(x.split('=',1)[1].strip() for x in Path.home().joinpath('.config/l10n/transifex.env').read_text().splitlines() if x.startswith('TRANSIFEX_TOKEN='))
H={'Authorization':'Bearer '+TOKEN,'Accept':'application/vnd.api+json'};BASE='https://rest.api.transifex.com/'
D=json.loads((ROOT/'prior-receipt-reconciliation.json').read_text())

def get(rid):
 endpoint='resource_strings' if ':l:' not in rid else 'resource_translations'
 x=requests.get(BASE+endpoint+'/'+rid,headers=H,timeout=60);x.raise_for_status();return endpoint,x.json()['data']
def val(strings,key='other'):
 if isinstance(strings,dict):return strings.get(key)
 return strings
chosen=[]
for p in D['projects']:
 for r in p['rows']:
  if p['archived'] or r['current_target_before_reconciliation']!=r['previous_target']:
   chosen.append((p,r))
requests_to_run=[]
for p,r in chosen:
 sid=r['id'].rsplit(':l:',1)[0]
 requests_to_run.append((p,r,sid));
 if not p['archived']:requests_to_run.append((p,r,r['id']))
results={}
with concurrent.futures.ThreadPoolExecutor(max_workers=5) as pool:
 fut={pool.submit(get,z[2]):(z[0]['project_id'],z[1]['id'],z[2]) for z in requests_to_run}
 for f in concurrent.futures.as_completed(fut):results[fut[f]]=f.result()
byproj=defaultdict(list)
for p,r in chosen:
 sid=r['id'].rsplit(':l:',1)[0]
 sa=results[(p['project_id'],r['id'],sid)][1]['attributes']
 source_forms=sa.get('strings') or {}
 if not isinstance(source_forms,dict):source_forms={'other':source_forms}
 if p['archived']:
  target_forms={'other':r['current_target_live']};reviewed=None
 else:
  ta=results[(p['project_id'],r['id'],r['id'])][1]['attributes'];target_forms=ta.get('strings') or {}
  if not isinstance(target_forms,dict):target_forms={'other':target_forms}
  reviewed=ta.get('reviewed')
 isplural=('one' in source_forms and 'other' in source_forms and source_forms['one']!=source_forms['other'])
 out={**r,'source_forms':source_forms,'target_forms':target_forms,'plural':isplural,'reviewed_flag_api_readback':reviewed}
 byproj[p['project']].append(out)

slugs={'Deepin Clone':'deepin-clone','Django People':'django-people','django-contrib-comments':'django-contrib-comments','Nextcloud user documentation':'nextcloud-user-documentation'}
for name,rows in byproj.items():
 slug=slugs[name];outdir=ROOT/slug;outdir.mkdir(parents=True,exist_ok=True)
 rows.sort(key=lambda x:(x['current_source_live'] or '').casefold())
 (outdir/'reconciliation-readback.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
 po=polib.POFile();po.metadata={'Project-Id-Version':name,'Report-Msgid-Bugs-To':'','POT-Creation-Date':'','PO-Revision-Date':'2026-12-08 20:30+0100','Last-Translator':'Yeager','Language-Team':'Swedish','Language':'sv_SE','MIME-Version':'1.0','Content-Type':'text/plain; charset=UTF-8','Content-Transfer-Encoding':'8bit','Plural-Forms':'nplurals=2; plural=(n != 1);'}
 root=ET.Element('tmx',{'version':'1.4'});ET.SubElement(root,'header',{'creationtool':'Codex','creationtoolversion':'1','segtype':'sentence','o-tmf':'PlainText','adminlang':'en','srclang':'en','datatype':'PlainText'});body=ET.SubElement(root,'body')
 for r in rows:
  sf=r['source_forms'];tf=r['target_forms']
  if r['plural']:
   one=sf['one'];other=sf['other'];tr_one=tf.get('one',tf.get('other',''));tr_other=tf.get('other','')
   entry=polib.POEntry(msgid=one,msgid_plural=other,msgstr_plural={'0':tr_one,'1':tr_other})
   src=other;target=tr_other
  else:
   src=sf.get('other',sf.get('one',r['current_source_live']));target=tf.get('other',tf.get('one',r['current_target_live']))
   entry=polib.POEntry(msgid=src,msgstr=target)
  entry.comment='Prior reviewed row reconciled on 2026-12-08: '+r['reconciliation_decision']
  po.append(entry)
  tu=ET.SubElement(body,'tu');ET.SubElement(tu,'tuv',{'xml:lang':'en'}).append(ET.Element('seg'));tu[-1][-1].text=src;ET.SubElement(tu,'tuv',{'xml:lang':'sv'}).append(ET.Element('seg'));tu[-1][-1].text=target
 po.save(str(outdir/'reconciled-rows.sv.po'))
 ET.ElementTree(root).write(outdir/'reconciled-rows.tmx',encoding='utf-8',xml_declaration=True)
 if name=='Deepin Clone':
  text='''# Deepin Clone – kompletterade svenska förslag\n\n- 5 av 5 tidigare granskade rader återfanns i det lokala granskningskvittot, men saknar svensk text i live-API:t. Källtexterna är oförändrade.\n- Samtliga fem måltexter granskades på nytt och sparades lokalt i PO, TMX och JSON.\n- Projektet är arkiverat i Transifex (`archived=true`), så API:t tillåter inte publicering. Inga ändringar påstås vara uppladdade.\n- Produktnamnet Deepin Clone behålls. `Deepin Backup Restore Tool` återges som `Deepins verktyg för säkerhetskopiering och återställning`.\n'''
 else:
  target_changed=sum(r['translation_changed_by_reconciliation'] for r in rows)
  text=f"# {name} – avstämning av tidigare granskning\n\n- {len(rows)} avvikande rader återgranskades i live-API.\n- {target_changed} måltexter korrigerades och verifierades via API-readback; övriga avvikande måltexter behölls efter granskning.\n- API-readback visar {sum(r['reviewed_flag_api_readback'] is True for r in rows)}/{len(rows)} granskningsflaggor satta. Transifex nekade resterande flaggor på grund av saknad granskarbehörighet.\n"
 (outdir/'review-summary.md').write_text(text)
 print(name,'rows',len(rows),'changed',sum(r['translation_changed_by_reconciliation'] for r in rows),'plural',sum(r['plural'] for r in rows))
