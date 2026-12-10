import json
from pathlib import Path
import xml.etree.ElementTree as ET

D=Path(__file__).parent
root=Path(__file__).resolve().parents[4]
reviewed_ids=set()
def collect(value):
 if isinstance(value,dict):
  tid=value.get('translation_id')
  if tid:reviewed_ids.add(tid)
  for v in value.values():collect(v)
 elif isinstance(value,list):
  for v in value:collect(v)
for p in D.glob('batch-*-reviewed.json'):collect(json.loads(p.read_text()))
for name in ('quality-fixes.json','corrections-001.json'):
 p=D/name
 if p.exists():collect(json.loads(p.read_text()))
live=json.loads((D/'live-rows.json').read_text());live_by_id={r['translation_id']:r for r in live}
missing_live=reviewed_ids-live_by_id.keys()
if missing_live:raise SystemExit('Reviewed ID missing from authoritative live snapshot: '+next(iter(missing_live)))
tm=root/'tools/swedish-tm/sv-transifex-pcsx-redux-reviewed-20261210.tmx'
tree=ET.parse(tm);body=tree.getroot().find('body');ns={'xml':'http://www.w3.org/XML/1998/namespace'}
units={};duplicates=[]
for tu in list(body):
 tid=tu.findtext("prop[@type='x-transifex-id']")
 if not tid:continue
 if tid in units:
  duplicates.append(tid);body.remove(tu)
 else:units[tid]=tu
added=0;updated=0
for tid in sorted(reviewed_ids):
 r=live_by_id[tid];tu=units.get(tid)
 if tu is None:
  tu=ET.SubElement(body,'tu');ET.SubElement(tu,'prop',type='x-project').text='pcsx-redux';ET.SubElement(tu,'prop',type='x-resource').text='i18n/pcsx-redux.pot (main)';ET.SubElement(tu,'prop',type='x-transifex-id').text=tid;ET.SubElement(tu,'prop',type='x-reviewed-by').text='svlang-assisted-human-line-review';units[tid]=tu;added+=1
 else:updated+=1
 source=tu.find("tuv[@xml:lang='en']",ns)
 if source is None:source=ET.SubElement(tu,'tuv',{'{http://www.w3.org/XML/1998/namespace}lang':'en'});ET.SubElement(source,'seg')
 target=tu.find("tuv[@xml:lang='sv']",ns)
 if target is None:target=ET.SubElement(tu,'tuv',{'{http://www.w3.org/XML/1998/namespace}lang':'sv'});ET.SubElement(target,'seg')
 source.find('seg').text=r['source'];target.find('seg').text=r['target']
ET.indent(tree,space='  ');tree.write(tm,encoding='utf-8',xml_declaration=True)
# Independently reload and prove one exact TMU per reviewed ID with live text.
check=ET.parse(tm).getroot().find('body');found={};duplicates_after=[]
for tu in check:
 tid=tu.findtext("prop[@type='x-transifex-id']")
 if not tid:continue
 if tid in found:duplicates_after.append(tid)
 found[tid]=tu
if duplicates_after:raise SystemExit('Duplicate TMX IDs remain')
for tid in reviewed_ids:
 tu=found.get(tid);r=live_by_id[tid]
 if tu is None:raise SystemExit('Missing TMU '+tid)
 if tu.find("tuv[@xml:lang='en']/seg",ns).text!=r['source']:raise SystemExit('TMX source mismatch '+tid)
 if tu.find("tuv[@xml:lang='sv']/seg",ns).text!=r['target']:raise SystemExit('TMX target mismatch '+tid)
summary={'resource':'PCSX Redux / i18n/pcsx-redux.pot (main)','reviewed_ids':len(reviewed_ids),'tmx_units_matching_reviewed_ids':len(reviewed_ids),'added':added,'existing_updated_from_live':updated,'duplicates_removed':len(duplicates),'unmatched_tmx_ids':len(set(found)-reviewed_ids),'source_target_pairs_verified':len(reviewed_ids)}
(D/'tmx-reconcile-20261210.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2)+'\n')
print(json.dumps(summary,ensure_ascii=False))
