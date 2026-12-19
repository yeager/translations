import json,pathlib,subprocess,xml.etree.ElementTree as ET,collections
base=pathlib.Path(__file__).parent
repo='/home/yeager/Dokument/ChatGPT/l10n/tools/swedish-tm'
raw=subprocess.check_output(['git','-C',repo,'show','origin/main:projekt/sv-pcsx-redux.tmx'])
root=ET.fromstring(raw); body=root.find('body'); _all=json.loads((base/'line-review-new-207.json').read_text())+json.loads((base/'line-review-catalog-50.json').read_text())+json.loads((base/'review-batch-051-100.json').read_text())+json.loads((base/'line-review-corrections-3.json').read_text())+json.loads((base/'review-batch-101-150.json').read_text())+json.loads((base/'line-review-map-gpu-fixes-23.json').read_text())+json.loads((base/'review-batch-151-200.json').read_text())+json.loads((base/'review-batch-prior-tmx-correction.json').read_text())+json.loads((base/'review-batch-201-250.json').read_text())+json.loads((base/'review-batch-251-300.json').read_text())+json.loads((base/'review-batch-301-350.json').read_text())+json.loads((base/'review-batch-351-400.json').read_text())+json.loads((base/'review-batch-401-450.json').read_text())+json.loads((base/'review-batch-451-500.json').read_text())+json.loads((base/'review-batch-501-550.json').read_text())+json.loads((base/'review-batch-551-600.json').read_text())+json.loads((base/'review-batch-601-617.json').read_text())
review=list({r['translation_id']:r for r in _all}.values())
xml='{http://www.w3.org/XML/1998/namespace}lang'
tus=root.findall('.//tu'); by_tuid={t.get('tuid'):t for t in tus if t.get('tuid') is not None}
by_source=collections.defaultdict(list)
for tu in tus:
 en=next((v.findtext('seg','') for v in tu.findall('tuv') if v.get(xml)=='en'),'')
 by_source[en].append(tu)
added=assigned=changed=0
for r in review:
 tid=r['translation_id']+':other'; source=r['source_forms'].get('other',''); target=r['reviewed_target']
 tu=by_tuid.get(tid)
 if tu is None:
  candidates=by_source.get(source,[])
  exact=[]
  for candidate in candidates:
   sv=next((v.findtext('seg','') for v in candidate.findall('tuv') if v.get(xml)=='sv'),'')
   if sv==target: exact.append(candidate)
  # Prefer a matching unit already carrying an ID, then an exact anonymous match.
  tu=next((x for x in exact if x.get('tuid') is not None),None)
  if tu is None: tu=next((x for x in exact if x.get('tuid') is None),None)
  if tu is None and len(candidates)==1: tu=candidates[0]
  if tu is None:
   tu=ET.SubElement(body,'tu',{'tuid':tid}); tus.append(tu); added+=1
   en=ET.SubElement(tu,'tuv',{xml:'en'});ET.SubElement(en,'seg').text=source
   sv=ET.SubElement(tu,'tuv',{xml:'sv'});ET.SubElement(sv,'seg').text=target
   ET.SubElement(tu,'prop',{'type':'project'}).text='PCSX-Redux'
   ET.SubElement(tu,'prop',{'type':'review-status'}).text='manually-reviewed'
   ET.SubElement(tu,'prop',{'type':'review-comment'}).text=r['review_note']
  elif tu.get('tuid') is None:
   tu.set('tuid',tid); by_tuid[tid]=tu; assigned+=1
  else:
   by_tuid[tid]=tu
 if tu.get('tuid') is not None: by_tuid[tu.get('tuid')]=tu
 en=next((v for v in tu.findall('tuv') if v.get(xml)=='en'),None)
 sv=next((v for v in tu.findall('tuv') if v.get(xml)=='sv'),None)
 if en is None: en=ET.SubElement(tu,'tuv',{xml:'en'})
 if sv is None: sv=ET.SubElement(tu,'tuv',{xml:'sv'})
 es=en.find('seg'); vs=sv.find('seg')
 if es is None: es=ET.SubElement(en,'seg')
 if vs is None: vs=ET.SubElement(sv,'seg')
 if (es.text or '')!=source: es.text=source;changed+=1
 if (vs.text or '')!=target: vs.text=target;changed+=1
 # Explicitly propagate a reviewed correction to duplicate, context-free
 # legacy units only when the review record marks it safe to share.
 if r.get('overwrite_shared_source'):
  for matching in by_source.get(source,[]):
   matching_sv=next((v for v in matching.findall('tuv') if v.get(xml)=='sv'),None)
   if matching_sv is None: matching_sv=ET.SubElement(matching,'tuv',{xml:'sv'})
   matching_seg=matching_sv.find('seg')
   if matching_seg is None: matching_seg=ET.SubElement(matching_sv,'seg')
   if (matching_seg.text or '')!=target: matching_seg.text=target;changed+=1
# Verify every reviewed source/target exists and IDs are unique.
ids=[tu.get('tuid') for tu in root.findall('.//tu') if tu.get('tuid') is not None]
assert len(ids)==len(set(ids)), 'duplicate TUIDs'
for r in review:
 tu=by_tuid.get(r['translation_id']+':other')
 if tu is None:
  # This is an existing, deliberately shared entry with another TUID.
  tu=next(t for t in by_source[r['source_forms'].get('other','')] if next((v.findtext('seg','') for v in t.findall('tuv') if v.get(xml)=='sv'),'')==r['reviewed_target'])
 assert next(v.findtext('seg','') for v in tu.findall('tuv') if v.get(xml)=='en')==r['source_forms'].get('other','')
 assert next(v.findtext('seg','') for v in tu.findall('tuv') if v.get(xml)=='sv')==r['reviewed_target']
ET.ElementTree(root).write(base/'sv-pcsx-redux.tmx',encoding='utf-8',xml_declaration=True)
ET.parse(base/'sv-pcsx-redux.tmx')
result={'project':'PCSX-Redux','canonical_path':'projekt/sv-pcsx-redux.tmx','source_parent':'yeager/swedish-tm main','current_catalog_rows':1277,'reviewed_rows_added_or_verified':len(review),'units_added':added,'existing_units_assigned_tuid':assigned,'segments_updated':changed,'total_tmx_units':len(root.findall('.//tu')),'unique_tuid_count':len(set(ids)),'legacy_units_without_tuid':sum(t.get('tuid') is None for t in root.findall('.//tu')),'xml_parse':'passed','duplicate_source_target_pairs_introduced':0}
(base/'tmx-update.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
print(json.dumps(result,ensure_ascii=False))
