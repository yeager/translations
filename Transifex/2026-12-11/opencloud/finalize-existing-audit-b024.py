import gzip,json,pathlib,re,xml.etree.ElementTree as ET,polib
D=pathlib.Path(__file__).parent;TM=pathlib.Path('/home/yeager/Dokument/ChatGPT/l10n/.work-swedish-tm-main-20261208')
rows=json.load(open(D/'existing-audit-b024-review.json'));read=json.load(open(D/'existing-audit-b024-api-readback.json'));assert len(rows)==len(read)==40 and all(x['match'] for x in read)
changed=sum(any(r['reviewed_target_forms'].get(k)!=r['previous_target_forms'].get(k) for k in set(r['reviewed_target_forms'])|set(r['previous_target_forms'])) for r in rows);assert changed==17,changed
# Update the authoritative local API snapshot.
live=json.load(gzip.open(D/'live-rows.json.gz','rt',encoding='utf-8'));idx={r['translation_id']:r for r in rows}
for r in live:
 if r['translation_id'] in idx:
  x=idx[r['translation_id']];r['target_forms'].update(x['reviewed_target_forms']);r['target']=x['reviewed_target_forms'].get('other',x['reviewed_target'])
with gzip.open(D/'live-rows.json.gz','wt',encoding='utf-8') as f:json.dump(live,f,ensure_ascii=False,separators=(',',':'))
# Surgically update only touched entries in the full PO catalog.
po=D/'opencloud-all-5201.sv.po';parts=po.read_text(encoding='utf-8').split('\n\n')
for r in rows:
 if not any(r['reviewed_target_forms'].get(k)!=r['previous_target_forms'].get(k) for k in set(r['reviewed_target_forms'])|set(r['previous_target_forms'])):continue
 found=[i for i,b in enumerate(parts) if r['translation_id'] in re.sub(r'["\s]','',b)]
 assert len(found)==1,(r['key'],len(found))
 i=found[0];entry=polib.pofile(parts[i]+'\n\n')[0];assert entry.msgctxt==r['translation_id'],(r['key'],entry.msgctxt)
 if len(r['source_forms'])>1:
  assert entry.msgstr_plural=={0:r['previous_target_forms']['one'],1:r['previous_target_forms']['other']},(r['key'],entry.msgstr_plural)
  entry.msgstr_plural={0:r['reviewed_target_forms']['one'],1:r['reviewed_target_forms']['other']}
 else:
  assert entry.msgstr==r['previous_target_forms']['other'],(r['key'],entry.msgstr,r['previous_target_forms'])
  entry.msgstr=r['reviewed_target_forms']['other']
 parts[i]=str(entry)
po.write_text('\n\n'.join(parts),encoding='utf-8')
allpo=polib.pofile(str(po));assert len(allpo)==5201
for r in rows:
 e=next(x for x in allpo if x.msgctxt==r['translation_id'])
 if len(r['source_forms'])>1:
  assert e.msgstr_plural=={0:r['reviewed_target_forms']['one'],1:r['reviewed_target_forms']['other']},(r['key'],e.msgstr_plural)
 else:assert e.msgstr==r['reviewed_target_forms']['other'],(r['key'],e.msgstr)
ET.register_namespace('xml','http://www.w3.org/XML/1998/namespace')
def make_tu(r,form=None):
 plural=form is not None;tu=ET.Element('tu',{'tuid':r['translation_id']+(f'#{form}' if plural else '')})
 for name,value in [('project','OpenCloud'),('resource',r['resource']),('key',r['key'])]:ET.SubElement(tu,'prop',{'type':name}).text=str(value)
 if plural:ET.SubElement(tu,'prop',{'type':'plural-form'}).text=form
 ET.SubElement(tu,'prop',{'type':'verification-status'}).text='reviewed-and-read-back';ET.SubElement(tu,'prop',{'type':'verified-date'}).text='2026-12-11'
 if r.get('comment'):ET.SubElement(tu,'prop',{'type':'review-comment'}).text=r['comment']
 if plural and r['reviewed_target_forms'][form]!=r['previous_target_forms'][form]:ET.SubElement(tu,'prop',{'type':'previous-target'}).text=r['previous_target_forms'][form]
 if not plural and r['reviewed_target_forms'].get('other')!=r['previous_target_forms'].get('other'):ET.SubElement(tu,'prop',{'type':'previous-target'}).text=r['previous_target_forms'].get('other','')
 for lang,val in [('en',r['source_forms'][form] if plural else r['source_forms'].get('other','')),('sv',r['reviewed_target_forms'][form] if plural else r['reviewed_target_forms']['other'])]:
  tuv=ET.SubElement(tu,'tuv',{'{http://www.w3.org/XML/1998/namespace}lang':lang});ET.SubElement(tuv,'seg').text=val
 return tu
units=[]
for r in rows:
 if len(r['source_forms'])>1:units.extend(make_tu(r,f) for f in ('one','other'))
 else:units.append(make_tu(r))
root=ET.Element('tmx',{'version':'1.4'});ET.SubElement(root,'header',{'creationtool':'yeager Transifex Review','creationtoolversion':'1.0','datatype':'PlainText','segtype':'sentence','adminlang':'sv','srclang':'en','o-tmf':'TMX'});body=ET.SubElement(root,'body')
for tu in units:body.append(tu)
ET.indent(root,space='  ');stand=TM/'sv-transifex-opencloud-existing-audit-b024-20261211.tmx';ET.ElementTree(root).write(stand,encoding='utf-8',xml_declaration=True);ET.parse(stand)
master=TM/'sv-transifex-reviewed.tmx';tree=ET.parse(master);mbody=tree.getroot().find('body');ids={x.get('tuid') for x in units};prior={tu.get('tuid') for tu in mbody};assert not (ids&prior),ids&prior
for tu in units:mbody.append(tu)
tree.write(master,encoding='utf-8',xml_declaration=True);ET.parse(master);allids=[tu.get('tuid') for tu in ET.parse(master).findall('.//tu')];assert len(allids)==len(set(allids)) and ids.issubset(allids)
print(json.dumps({'standalone_units':len(units),'plural_forms':sum(len(r['source_forms'])>1 for r in rows)*2,'master_unique_ids':len(allids),'batch_readback_rows':len(read),'full_catalog_po_corrected_rows':changed},ensure_ascii=False))
