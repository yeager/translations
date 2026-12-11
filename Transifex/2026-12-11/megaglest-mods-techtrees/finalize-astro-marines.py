import json, requests
from pathlib import Path
from xml.etree import ElementTree as ET
D=Path(__file__).parent
rows=json.loads((D/'live-rows.json').read_text()); receipt=json.loads((D/'apply-receipt.json').read_text())
byid={x['translation_id']:x for x in receipt}
for r in rows:
    if r['translation_id'] in byid:
        r['target_forms']={'other':byid[r['translation_id']]['target']}
        r['translated']=True
(D/'live-rows.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
# Fresh project-wide live stats.
token=next(x.split('=',1)[1].strip() for x in (Path.home()/'.config/l10n/transifex.env').read_text().splitlines() if x.startswith('TRANSIFEX_TOKEN='))
h={'Authorization':'Bearer '+token,'Accept':'application/vnd.api+json'}
u='https://rest.api.transifex.com/resource_language_stats'; params={'filter[project]':'o:megaglest:p:megaglest-mods-techtrees','filter[language]':'l:sv'}; stats=[]
while u:
    res=requests.get(u,headers=h,params=params,timeout=60); res.raise_for_status(); d=res.json(); stats.extend(d['data']); u=d.get('links',{}).get('next'); params={}
(D/'stats.json').write_text(json.dumps(stats,ensure_ascii=False,indent=2)+'\n')
# Generate standalone TMX for this batch and safely merge by translation id.
ET.register_namespace('xml','http://www.w3.org/XML/1998/namespace')
root=ET.Element('tmx',{'version':'1.4'}); ET.SubElement(root,'header',{'creationtool':'yeager Transifex Review','creationtoolversion':'1.0','datatype':'PlainText','segtype':'sentence','adminlang':'sv','srclang':'en','o-tmf':'TMX'}); body=ET.SubElement(root,'body')
rowmap={r['translation_id']:r for r in rows}
for item in receipt:
    r=rowmap[item['translation_id']]
    tu=ET.SubElement(body,'tu',{'tuid':item['translation_id']})
    for name,value in [('project','MegaGlest Mods: Techtrees'),('resource',r['resource']),('key',r['key']),('verification-status','reviewed-and-read-back'),('verified-date','2026-12-11')]:
        ET.SubElement(tu,'prop',{'type':name}).text=value
    if r.get('context'): ET.SubElement(tu,'prop',{'type':'context'}).text=r['context']
    for lang,text in [('en',item['source']),('sv',item['target'])]:
        tuv=ET.SubElement(tu,'tuv',{'{http://www.w3.org/XML/1998/namespace}lang':lang}); ET.SubElement(tuv,'seg').text=text
standalone=D/'sv-transifex-meglest-techtrees-astro-marines-20261211.tmx'
ET.indent(root,space='  '); standalone.write_bytes(b"<?xml version='1.0' encoding='utf-8'?>\n"+ET.tostring(root,encoding='utf-8')+b'\n')
# Merge into root-level TMX while preserving existing file bytes/content formatting.
tm=Path('/home/yeager/.codex/worktrees/swedish-tm-publish-20261210/sv-transifex-reviewed.tmx')
raw=tm.read_text(encoding='utf-8')
for item in receipt:
    if f'tuid="{item["translation_id"]}"' in raw:
        raise RuntimeError('Duplicate TMX id already exists: '+item['translation_id'])
fragment=[]
for child in list(body):
    fragment.append(ET.tostring(child,encoding='unicode'))
insert='\n'.join('    '+line for chunk in fragment for line in chunk.splitlines())+'\n'
needle='  </body>'
if raw.count(needle)!=1: raise RuntimeError('Unexpected TMX body terminator')
raw=raw.replace(needle,insert+needle)
tm.write_text(raw,encoding='utf-8')
# Validate the standalone and merged XML, unique IDs, and batch presence.
for p in (standalone,tm):
    tree=ET.parse(p); ids=[x.get('tuid') for x in tree.findall('.//tu')]
    if len(ids)!=len(set(ids)): raise RuntimeError(f'Duplicate tuid in {p}')
    if p==standalone and len(ids)!=len(receipt): raise RuntimeError('Standalone TMX count mismatch')
print(json.dumps({'updated_snapshot_rows':len(receipt),'fresh_total_strings':sum(x['attributes']['total_strings'] for x in stats),'fresh_translated_strings':sum(x['attributes']['translated_strings'] for x in stats),'fresh_empty_strings':sum(x['attributes']['untranslated_strings'] for x in stats),'fresh_reviewed_strings':sum(x['attributes']['reviewed_strings'] for x in stats),'standalone_tmx':len(receipt),'global_tmx_bytes':tm.stat().st_size},ensure_ascii=False))
