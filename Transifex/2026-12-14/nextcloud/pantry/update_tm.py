import json,pathlib,xml.etree.ElementTree as ET
p=pathlib.Path('/home/yeager/.codex/worktrees/nextcloud/swedish-tm/sv-transifex-nextcloud.tmx'); root=ET.parse(p).getroot(); body=root.find('body'); assert body is not None
existing={tu.get('tuid') for tu in body.findall('tu')}
outdir=pathlib.Path(__file__).parent
old=json.load(open('/home/yeager/.codex/worktrees/translations-review-publish/Transifex/2026-12-12/nextcloud/pantry/api-readback.json'))
new=json.load(open(outdir/'pantry-reviewed-batch-001.json'))['rows'] + json.load(open(outdir/'pantry-reviewed-batch-002.json'))['rows'] + json.load(open(outdir/'pantry-reviewed-batch-003.json'))['rows'] + json.load(open(outdir/'pantry-reviewed-batch-004.json'))['rows'] + json.load(open(outdir/'pantry-reviewed-batch-005.json'))['rows'] + json.load(open(outdir/'pantry-reviewed-batch-006.json'))['rows'] + json.load(open(outdir/'pantry-reviewed-batch-007.json'))['rows'] + json.load(open(outdir/'pantry-reviewed-batch-008.json'))['rows'] + json.load(open(outdir/'pantry-reviewed-batch-009.json'))['rows'] + json.load(open(outdir/'pantry-reviewed-batch-010.json'))['rows']
retro=json.load(open(outdir/'pantry-retroactive-terminology-fixes.json'))['changes']
retro_plural=json.load(open(outdir/'pantry-retroactive-plural-form-fixes.json'))['changes']
overrides={}
for item in retro+retro_plural: overrides.setdefault(item['source_id'],{}).update(item['new'])
override_tu={item['translation_id']+':'+form:text for item in retro+retro_plural for form,text in item['new'].items()}
for row in new:
    if row['source_id'] in overrides: row['target'].update(overrides[row['source_id']])
entries=[]
for row in old:
    sid=row['key_id']; tid=row['id']; src=row['source_forms']; tgt=row['target_forms']
    for form in src:
        entries.append((tid+':'+form,src[form],tgt[form],'2026-12-12'))
for row in new:
    for form,source in row['source'].items(): entries.append((row['translation_id']+':'+form,source,row['target'][form],'2026-12-14'))
assert len(entries)==507,len(entries)
for tuid,source,target,day in entries:
    if tuid in existing:
        if tuid in override_tu:
            tu=next(tu for tu in body.findall('tu') if tu.get('tuid')==tuid)
            tuv=next(tuv for tuv in tu.findall('tuv') if tuv.get('{http://www.w3.org/XML/1998/namespace}lang')=='sv')
            tuv.find('seg').text=override_tu[tuid]
        continue
    tu=ET.SubElement(body,'tu',tuid=tuid)
    for k,v in [('x-project','Nextcloud'),('x-resource','pantry'),('x-review-date',day),('x-reviewed','true')]: ET.SubElement(tu,'prop',type=k).text=v
    for lang,text in [('en',source),('sv',target)]:
        tuv=ET.SubElement(tu,'tuv',{'{http://www.w3.org/XML/1998/namespace}lang':lang}); ET.SubElement(tuv,'seg').text=text
ET.indent(root,space='  '); ET.ElementTree(root).write(p,encoding='utf-8',xml_declaration=True)
# Project-only TMX contains the previously reviewed 93 rows plus this verified batch.
tmx=ET.Element('tmx',version='1.4'); ET.SubElement(tmx,'header',creationtool='yeager-l10n-review',creationtoolversion='1',segtype='sentence',o_tmf='PlainText',adminlang='en',srclang='en',datatype='PlainText'); b=ET.SubElement(tmx,'body')
for tuid,source,target,day in entries:
    tu=ET.SubElement(b,'tu',tuid=tuid)
    for k,v in [('x-project','Nextcloud'),('x-resource','pantry'),('x-review-date',day),('x-reviewed','true')]: ET.SubElement(tu,'prop',type=k).text=v
    for lang,text in [('en',source),('sv',target)]:
        tuv=ET.SubElement(tu,'tuv',{'{http://www.w3.org/XML/1998/namespace}lang':lang}); ET.SubElement(tuv,'seg').text=text
ET.indent(tmx,space='  '); ET.ElementTree(tmx).write(outdir/'pantry-reviewed-through-2026-12-14.tmx',encoding='utf-8',xml_declaration=True)
# Verify root TMX entries are unique and all expected records exist.
ids=[tu.get('tuid') for tu in ET.parse(p).getroot().find('body').findall('tu')]; assert len(ids)==len(set(ids))
assert all(x[0] in set(ids) for x in entries)
print('reviewed Pantry forms added to canonical TMX:',sum(x[0] not in existing for x in entries),'canonical total',len(ids),'Pantry reviewed forms',len(entries))
