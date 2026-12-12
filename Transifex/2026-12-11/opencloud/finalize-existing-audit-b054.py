import json,gzip,xml.etree.ElementTree as ET
from pathlib import Path
import polib
base=Path(__file__).parent
rows=json.loads((base/'existing-audit-b054-review.json').read_text())
read=json.loads((base/'existing-audit-b054-api-readback.json').read_text())
assert len(rows)==len(read)==40 and all(x['match'] for x in read)
# Update both POs by stable Transifex ID.
for name in ('existing-audit-b054.sv.po','opencloud-all-5201.sv.po'):
    path=base/name; po=polib.pofile(str(path)); byid={e.msgctxt:e for e in po if e.msgctxt}
    for row in rows:
        entry=byid.get(row['translation_id'])
        if entry is None: continue
        entry.msgstr_plural={0:row['reviewed_target_forms']['one'],1:row['reviewed_target_forms']['other']}
    po.save(str(path))
# Update latest local API snapshot, preserving actual review flags.
livepath=base/'live-rows.json.gz'
with gzip.open(livepath,'rt',encoding='utf-8') as f: live=json.load(f)
byid={x['translation_id']:x for x in live}
for row in rows:
    x=byid[row['translation_id']]
    x['target_forms']=row['reviewed_target_forms']
    x['target']=row['reviewed_target_forms']['other']
# Ensure latest review state does not assert flags that failed on API.
with gzip.open(livepath,'wt',encoding='utf-8') as f: json.dump(live,f,ensure_ascii=False,separators=(',',':'))
# Build standalone TMX with one TU per plural form; update cumulative TM by ID.
ET.register_namespace('xml','http://www.w3.org/XML/1998/namespace')
root=ET.Element('tmx',{'version':'1.4'})
ET.SubElement(root,'header',{'creationtool':'yeager Transifex Review','creationtoolversion':'1.0','datatype':'PlainText','segtype':'sentence','adminlang':'sv','srclang':'en','o-tmf':'TMX'})
body=ET.SubElement(root,'body')
master=Path('/home/yeager/Dokument/ChatGPT/l10n/.work-swedish-tm-main-20261208/sv-transifex-reviewed.tmx')
tree=ET.parse(master); mbody=tree.getroot().find('body'); index={tu.get('tuid'):tu for tu in mbody.findall('tu')}
for row in rows:
    for form in ('one','other'):
        tid=row['translation_id']+'#'+form
        source=row['source_forms'][form]; target=row['reviewed_target_forms'][form]
        if tid in index: tu=index[tid]
        else: tu=ET.SubElement(mbody,'tu',{'tuid':tid}); index[tid]=tu
        for child in list(tu): tu.remove(child)
        for k,v in [('project','OpenCloud'),('resource',row['resource']),('key',row['key']),('plural-form',form),('verification-status','reviewed-and-read-back'),('verified-date','2026-12-12'),('review-comment',row['reviewer_note'])]:
            ET.SubElement(tu,'prop',{'type':k}).text=v
        for lang,text in [('en',source),('sv',target)]:
            tuv=ET.SubElement(tu,'tuv',{'{http://www.w3.org/XML/1998/namespace}lang':lang})
            ET.SubElement(tuv,'seg').text=text
        stand=ET.SubElement(body,'tu',{'tuid':tid})
        for k,v in [('project','OpenCloud'),('resource',row['resource']),('key',row['key']),('plural-form',form),('verification-status','reviewed-and-read-back'),('verified-date','2026-12-12'),('review-comment',row['reviewer_note'])]: ET.SubElement(stand,'prop',{'type':k}).text=v
        for lang,text in [('en',source),('sv',target)]:
            tuv=ET.SubElement(stand,'tuv',{'{http://www.w3.org/XML/1998/namespace}lang':lang}); ET.SubElement(tuv,'seg').text=text
ET.indent(tree,space='  '); tree.write(master,encoding='utf-8',xml_declaration=True)
out=Path('/home/yeager/Dokument/ChatGPT/l10n/.work-swedish-tm-main-20261208/sv-transifex-opencloud-existing-audit-b054-20261212.tmx')
ET.indent(root,space='  '); ET.ElementTree(root).write(out,encoding='utf-8',xml_declaration=True)
print(json.dumps({'updated_review_rows':40,'full_po_entries':len(polib.pofile(str(base/'opencloud-all-5201.sv.po'))),'tm_units':len(body),'live_snapshot_rows':len(live)},ensure_ascii=False))
