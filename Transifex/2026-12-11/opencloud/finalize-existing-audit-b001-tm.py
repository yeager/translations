import gzip,json,pathlib,re,xml.etree.ElementTree as ET
D=pathlib.Path(__file__).parent;TM=pathlib.Path('/home/yeager/Dokument/ChatGPT/l10n/.work-swedish-tm-main-20261208');rows=json.load(open(D/'existing-audit-b001-review.json'));read=json.load(open(D/'existing-audit-b001-api-readback.json'));assert len(rows)==len(read)==40 and all(x['match'] for x in read)
# Update API snapshot only for the target forms changed by this audited batch.
live=json.load(gzip.open(D/'live-rows.json.gz','rt'));idx={r['translation_id']:r for r in rows}
for r in live:
 if r['translation_id'] in idx:
  r['target_forms']['other']=idx[r['translation_id']]['reviewed_target'];r['target']=idx[r['translation_id']]['reviewed_target']
with gzip.open(D/'live-rows.json.gz','wt',encoding='utf-8') as f:json.dump(live,f,ensure_ascii=False,separators=(',',':'))
# Keep the full-catalog PO snapshot current without reformatting unrelated entries.
po=D/'opencloud-all-5201.sv.po';parts=po.read_text(encoding='utf-8').split('\n\n');changed=0
for i,block in enumerate(parts):
 flat=re.sub(r'["\s]','',block)
 for r in rows:
  if r['reviewed_target']!=r['previous_target'] and r['translation_id'] in flat:
   assert 'msgstr ' in block
   new=re.sub(r'(?m)^msgstr "[^"\\]*(?:\\.[^"\\]*)*"$', 'msgstr '+json.dumps(r['reviewed_target'],ensure_ascii=False),block,count=1)
   assert new!=block,(r['translation_id'],'msgstr not replaced')
   parts[i]=new;block=new;changed+=1
assert changed==3,changed;po.write_text('\n\n'.join(parts),encoding='utf-8')
ET.register_namespace('xml','http://www.w3.org/XML/1998/namespace')
root=ET.Element('tmx',{'version':'1.4'});ET.SubElement(root,'header',{'creationtool':'yeager Transifex Review','creationtoolversion':'1.0','datatype':'PlainText','segtype':'sentence','adminlang':'sv','srclang':'en','o-tmf':'TMX'});body=ET.SubElement(root,'body')
for r in rows:
 tu=ET.SubElement(body,'tu',{'tuid':r['translation_id']})
 for name,value in [('project','OpenCloud'),('resource',r['resource']),('key',r['key']),('verification-status','reviewed-and-read-back'),('verified-date','2026-12-11')]:ET.SubElement(tu,'prop',{'type':name}).text=value
 if r.get('comment'):ET.SubElement(tu,'prop',{'type':'review-comment'}).text=r['comment']
 if r['reviewed_target']!=r['previous_target']:ET.SubElement(tu,'prop',{'type':'previous-target'}).text=r['previous_target']
 for lang,val in [('en',r['source_forms'].get('other','')),('sv',r['reviewed_target'])]:
  tuv=ET.SubElement(tu,'tuv',{'{http://www.w3.org/XML/1998/namespace}lang':lang});ET.SubElement(tuv,'seg').text=val
ET.indent(root,space='  ');stand=TM/'sv-transifex-opencloud-existing-audit-b001-20261211.tmx';ET.ElementTree(root).write(stand,encoding='utf-8',xml_declaration=True);ET.parse(stand)
master=TM/'sv-transifex-reviewed.tmx';raw=master.read_text(encoding='utf-8');new=[]
for r in rows:
 tid=r['translation_id'];pat=re.compile(r'    <tu tuid="'+re.escape(tid)+r'">.*?    </tu>\n',re.S);m=pat.search(raw)
 if m:raw=raw[:m.start()]+raw[m.end():]
 tu=ET.Element('tu',{'tuid':tid})
 for name,value in [('project','OpenCloud'),('resource',r['resource']),('key',r['key']),('verification-status','reviewed-and-read-back'),('verified-date','2026-12-11')]:ET.SubElement(tu,'prop',{'type':name}).text=value
 if r.get('comment'):ET.SubElement(tu,'prop',{'type':'review-comment'}).text=r['comment']
 if r['reviewed_target']!=r['previous_target']:ET.SubElement(tu,'prop',{'type':'previous-target'}).text=r['previous_target']
 for lang,val in [('en',r['source_forms'].get('other','')),('sv',r['reviewed_target'])]:
  tuv=ET.SubElement(tu,'tuv',{'{http://www.w3.org/XML/1998/namespace}lang':lang});ET.SubElement(tuv,'seg').text=val
 new.append(ET.tostring(tu,encoding='unicode'))
insert=''.join('    '+line+'\n' for chunk in new for line in chunk.splitlines());needle='  </body>';assert raw.count(needle)==1;raw=raw.replace(needle,insert+needle);master.write_text(raw,encoding='utf-8');ET.parse(master)
ids=[tu.get('tuid') for tu in ET.parse(master).findall('.//tu')];assert len(ids)==len(set(ids)) and all(r['translation_id'] in ids for r in rows)
print(json.dumps({'standalone_units':len(ET.parse(stand).findall('.//tu')),'master_unique_ids':len(ids),'batch_readback':40,'full_catalog_po_corrected':changed},ensure_ascii=False))
