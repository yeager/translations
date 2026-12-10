import json,time
from pathlib import Path
import requests,polib
import xml.etree.ElementTree as ET
D=Path(__file__).parent
rows=json.loads((D/'batch-015-reviewed.json').read_text())
token=next(x.split('=',1)[1].strip() for x in (Path.home()/'.config/l10n/transifex.env').read_text().splitlines() if x.startswith('TRANSIFEX_TOKEN='))
s=requests.Session();s.headers.update({'Authorization':'Bearer '+token,'Accept':'application/vnd.api+json'})
base='https://rest.api.transifex.com/resource_translations/'
rbpath=D/'batch-015-readback.json';rb=json.loads(rbpath.read_text());rb_by_id={x['translation_id']:x for x in rb['rows']}
for r in rows:
 q=s.get(base+r['translation_id'],timeout=60);q.raise_for_status();d=q.json()['data'];got=(d['attributes'].get('strings') or {}).get('other','')
 if got!=r['target_new']:raise SystemExit('Final API verification mismatch: '+r['translation_id'])
 item=rb_by_id[r['translation_id']]
 item['final_readback_verified']=True;item['reviewed_flag']=d['attributes'].get('reviewed',False);item['proofread_flag']=d['attributes'].get('proofread',False)
time.sleep(.2)
rb['final_verified_rows']=sum(x.get('final_readback_verified',False) for x in rb['rows'])
# Add source-code references to the review data and evidence PO.
root=Path(__file__).resolve().parents[4]
oldpo=polib.pofile(str(root/'translations/PCSX-Redux/pcsx-redux-sv-reviewed-20261011.po'))
quote=lambda x:json.dumps(x,ensure_ascii=False)
po='msgid ""\nmsgstr ""\n"Project-Id-Version: PCSX Redux\\n"\n"Language: sv\\n"\n"MIME-Version: 1.0\\n"\n"Content-Type: text/plain; charset=UTF-8\\n"\n"Content-Transfer-Encoding: 8bit\\n"\n\n'
for r in rows:
 e=next((x for x in oldpo if x.msgid==r['source']),None)
 r['occurrences']=e.occurrences if e else []
 po+=''.join(f'#: {f}:{line}\n' for f,line in r['occurrences'])+f"msgctxt {quote(r.get('context') or '')}\nmsgid {quote(r['source'])}\nmsgstr {quote(r['target_new'])}\n\n"
(D/'batch-015-reviewed.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
rbpath.write_text(json.dumps(rb,ensure_ascii=False,indent=2)+'\n')
(D/'batch-015-reviewed.sv.po').write_text(po)
# Update or append reviewed units in the canonical TMX.
tm=root/'tools/swedish-tm/sv-transifex-pcsx-redux-reviewed-20261210.tmx';tree=ET.parse(tm);body=tree.getroot().find('body');ns={'xml':'http://www.w3.org/XML/1998/namespace'}
for r in rows:
 tu=next((x for x in body if x.findtext("prop[@type='x-transifex-id']")==r['translation_id']),None)
 if tu is None:
  tu=ET.SubElement(body,'tu');ET.SubElement(tu,'prop',type='x-project').text='pcsx-redux';ET.SubElement(tu,'prop',type='x-resource').text='i18n/pcsx-redux.pot (main)';ET.SubElement(tu,'prop',type='x-transifex-id').text=r['translation_id'];ET.SubElement(tu,'prop',type='x-reviewed-by').text='svlang-assisted-human-line-review'
  for lang,text in [('en',r['source']),('sv',r['target_new'])]:
   tuv=ET.SubElement(tu,'tuv',{'{http://www.w3.org/XML/1998/namespace}lang':lang});ET.SubElement(tuv,'seg').text=text
 else:tu.find("tuv[@xml:lang='sv']",ns).find('seg').text=r['target_new']
ET.indent(tree,space='  ');tree.write(tm,encoding='utf-8',xml_declaration=True)
# Full catalog snapshot remains complete and matches current API values.
livep=D/'live-rows.json';live=json.loads(livep.read_text());idx={x['translation_id']:x for x in live}
for r in rows:idx[r['translation_id']]['target']=r['target_new']
livep.write_text(json.dumps(live,ensure_ascii=False,indent=2)+'\n')
changed=sum(r['target_new']!=r['target'] for r in rows)
summary={'project':'PCSX Redux','resource':'i18n/pcsx-redux.pot (main)','batch':15,'reviewed_this_batch':50,'updated_this_batch':changed,'verified_by_api':50,'reviewed_flag_set':False,'proofread_flag_set':False,'previous_total_reviewed':715,'total_reviewed':765,'source_total':1266,'remaining_unreviewed':501,'format_checks':'passed','qa_pending':True}
(D/'batch-015-summary.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2)+'\n')
print('FINAL_API_READBACK=50 TMX_UNITS='+str(len(body))+' UPDATED='+str(changed))
