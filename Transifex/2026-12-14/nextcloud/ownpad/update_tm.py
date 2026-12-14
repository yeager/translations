import xml.etree.ElementTree as ET, json, pathlib
p=pathlib.Path('/home/yeager/.codex/worktrees/nextcloud/swedish-tm/sv-transifex-nextcloud.tmx')
r=ET.parse(p).getroot(); body=r.find('body')
assert body is not None
existing={tu.get('tuid') for tu in body.findall('tu')}
d=json.loads(pathlib.Path(__file__).with_name('ownpad-live-readback.json').read_text())
added=0
for row in d['rows']:
    tuid=row['translation_id']+':other'
    if tuid in existing:
        continue
    tu=ET.SubElement(body,'tu',tuid=tuid)
    for key,val in [('x-project','Nextcloud'),('x-resource','ownpad'),('x-review-date','2026-12-14'),('x-reviewed','true')]: ET.SubElement(tu,'prop',type=key).text=val
    for lang,text in [('en',row['source']['other']),('sv',row['target']['other'])]:
        tuv=ET.SubElement(tu,'tuv',{'{http://www.w3.org/XML/1998/namespace}lang':lang}); ET.SubElement(tuv,'seg').text=text
    added+=1
ET.indent(r,space='  ')
ET.ElementTree(r).write(p,encoding='utf-8',xml_declaration=True)
# Reparse and assert uniqueness / presence.
r2=ET.parse(p).getroot(); ids=[tu.get('tuid') for tu in r2.find('body').findall('tu')]
assert len(ids)==len(set(ids))
assert all(row['translation_id']+':other' in set(ids) for row in d['rows'])
print('added',added,'total',len(ids))
