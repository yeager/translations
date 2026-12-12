import gzip,json,pathlib,re,xml.etree.ElementTree as ET
D=pathlib.Path(__file__).parent;TM=pathlib.Path('/home/yeager/Dokument/ChatGPT/l10n/.work-swedish-tm-main-20261208');rows=json.load(open(D/'existing-audit-b041-review.json'));read=json.load(open(D/'existing-audit-b041-api-readback.json'));assert len(rows)==len(read)==40 and all(x['match'] for x in read)
live=json.load(gzip.open(D/'live-rows.json.gz','rt'));idx={r['translation_id']:r for r in rows}
for r in live:
 if r['translation_id'] in idx:
  r['target_forms']['other']=idx[r['translation_id']]['reviewed_target'];r['target']=idx[r['translation_id']]['reviewed_target']
with gzip.open(D/'live-rows.json.gz','wt',encoding='utf-8') as f:json.dump(live,f,ensure_ascii=False,separators=(',',':'))
po=D/'opencloud-all-5201.sv.po';parts=po.read_text(encoding='utf-8').split('\n\n');changed=0
for r in rows:
 if r['reviewed_target']==r['previous_target']:continue
 found=[]
 for i,b in enumerate(parts):
  if r['translation_id'] in re.sub(r'["\s]','',b):found.append(i)
 assert len(found)==1,(r['translation_id'],len(found))
 i=found[0];lines=parts[i].splitlines();indexes=[j for j,line in enumerate(lines) if line.startswith('msgstr ')]
 assert len(indexes)==1,(r['key'],indexes)
 j=indexes[0];assert lines[j].split(' ',1)[1].startswith('"'),r['key']
 # Existing target may be represented as one or more quoted continuation lines.
 old=[]
 for line in lines[j:]:
  if line.startswith('msgstr '):old.append(line[len('msgstr '):])
  elif line.startswith('"'):old.append(line)
  else:break
 import polib
 tmp='msgid \"\\n\"\n'+'\n'.join(lines[j:])+'\n\n';entry=polib.pofile(tmp)[0];assert entry.msgstr in {r['previous_target'],r['reviewed_target']},(r['key'],entry.msgstr,r['previous_target'],r['reviewed_target'])
 if entry.msgstr==r['previous_target'] and entry.msgstr!=r['reviewed_target']:
  parts[i]='\n'.join(lines[:j]+['msgstr '+json.dumps(r['reviewed_target'],ensure_ascii=False)]);changed+=1
assert changed in {0,sum(r['reviewed_target']!=r['previous_target'] for r in rows)} and sum(r['reviewed_target']!=r['previous_target'] for r in rows)==12
if changed:po.write_text('\n\n'.join(parts),encoding='utf-8')
ET.register_namespace('xml','http://www.w3.org/XML/1998/namespace')
def make_tu(r):
 tu=ET.Element('tu',{'tuid':r['translation_id']})
 for name,value in [('project','OpenCloud'),('resource',r['resource']),('key',r['key']),('verification-status','reviewed-and-read-back'),('verified-date','2026-12-12')]:ET.SubElement(tu,'prop',{'type':name}).text=value
 if r.get('comment'):ET.SubElement(tu,'prop',{'type':'review-comment'}).text=r['comment']
 if r['reviewed_target']!=r['previous_target']:ET.SubElement(tu,'prop',{'type':'previous-target'}).text=r['previous_target']
 for lang,val in [('en',r['source_forms'].get('other','')),('sv',r['reviewed_target'])]:
  tuv=ET.SubElement(tu,'tuv',{'{http://www.w3.org/XML/1998/namespace}lang':lang});ET.SubElement(tuv,'seg').text=val
 return tu
root=ET.Element('tmx',{'version':'1.4'});ET.SubElement(root,'header',{'creationtool':'yeager Transifex Review','creationtoolversion':'1.0','datatype':'PlainText','segtype':'sentence','adminlang':'sv','srclang':'en','o-tmf':'TMX'});body=ET.SubElement(root,'body')
for r in rows:body.append(make_tu(r))
ET.indent(root,space='  ');stand=TM/'sv-transifex-opencloud-existing-audit-b041-20261212.tmx';ET.ElementTree(root).write(stand,encoding='utf-8',xml_declaration=True);ET.parse(stand)
master=TM/'sv-transifex-reviewed.tmx';tree=ET.parse(master);mbody=tree.getroot().find('body');ids={r['translation_id'] for r in rows};prior={tu.get('tuid') for tu in mbody};assert not (ids&prior),ids&prior
for r in rows:mbody.append(make_tu(r))
tree.write(master,encoding='utf-8',xml_declaration=True);ET.parse(master);allids=[tu.get('tuid') for tu in ET.parse(master).findall('.//tu')];assert len(allids)==len(set(allids)) and ids.issubset(allids)
print(json.dumps({'standalone_units':len(body),'master_unique_ids':len(allids),'batch_readback':len(read),'full_catalog_po_corrected':changed},ensure_ascii=False))
