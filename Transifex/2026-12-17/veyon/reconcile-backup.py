import json, glob, xml.etree.ElementTree as ET
from pathlib import Path
P=Path(__file__).parent
TM=Path('/home/yeager/.codex/worktrees/swedish-tm/sv-transifex-veyon-4-11-20261210.tmx')
NS={'xml':'http://www.w3.org/XML/1998/namespace'}
allrows=[]; corrections={}
for f in sorted(P.glob('reviewed-rows-*.json')):
    for r in json.loads(f.read_text()): allrows.append(r)
for f in sorted(P.glob('review-batch-*-readback.json')):
    for r in json.loads(f.read_text()).get('confirmed',[]):
        if r.get('id'): corrections[r['id']]=r
        else: corrections[f"legacy:{Path(f).stem}:{r.get('row')}"] = r
# Attach API readbacks from earlier batch records where row record omitted them.
for r in allrows:
    ident=r['translation_id']; v=corrections.get(ident)
    if v:
        val=v.get('readback')
        if val is None: val=v.get('new')
        if val is None and v.get('target') is not None: val={'other':v['target']}
        if val is not None:
            r['api_readback']=val
            if val == r['reviewed_target']: r['review_status']='corrected-and-readback-confirmed'
            else: r['superseded_by_later_verified_value']=True
# Current summaries: all correction batch records plus reviewed rows;
# count unique actual value changes that have explicit API readback.
confirmed_ids=set()
for r in allrows:
    if r.get('row_by_row_reviewed') and r.get('old_target')!=r.get('reviewed_target') and r.get('api_readback')==r.get('reviewed_target'):
        confirmed_ids.add(r['translation_id'])
for ident,v in corrections.items():
    final=v.get('readback',v.get('new'))
    old=v.get('old')
    if final is None and v.get('target') is not None: final={'other':v['target']}
    if old is not None and final is not None and old!=final: confirmed_ids.add(ident)
# Persist consolidated row log as appendable review checkpoint.
(P/'reviewed-rows-all.json').write_text(json.dumps(allrows,ensure_ascii=False,indent=2)+'\n')
progress=json.loads((P/'review-progress.json').read_text())
progress['api_readback_confirmed_corrections']=len(confirmed_ids)
progress['last_updated']='2026-12-16'
(P/'review-progress.json').write_text(json.dumps(progress,ensure_ascii=False,indent=2)+'\n')
# Preserve existing TM entries and add only verified reviewed source/target pairs.
tree=ET.parse(TM); body=tree.getroot().find('body'); known={tu.attrib.get('tuid') for tu in body}
added=0
for r in allrows:
    if not r.get('row_by_row_reviewed'): continue
    if r['old_target']==r['reviewed_target'] or r.get('api_readback')!=r['reviewed_target']: continue
    rid=r['resource_string_id']; tuid=r['translation_id']
    # existing TMX may identify plural variants with a suffix; avoid duplicate by source/target pair too.
    src=r.get('source',{}).get('other',''); tgt=r.get('reviewed_target',{}).get('other','')
    if tuid in known or any((tu.find('tuv[@xml:lang="en"]/seg',NS) is not None and tu.find('tuv[@xml:lang="en"]/seg',NS).text==src and tu.find('tuv[@xml:lang="sv"]/seg',NS) is not None and tu.find('tuv[@xml:lang="sv"]/seg',NS).text==tgt) for tu in body): continue
    tu=ET.SubElement(body,'tu',{'tuid':tuid})
    for typ,val in [('project','Veyon'),('resource',r['resource'].rsplit(':',1)[-1]),('context',''),('source-string-id',rid),('verification-status','reviewed-and-read-back'),('verified-date','2026-12-16')]:
        if val: ET.SubElement(tu,'prop',{'type':typ}).text=val
    for lang,val in [('en',src),('sv',tgt)]:
        tuv=ET.SubElement(tu,'tuv',{f'{{{NS["xml"]}}}lang':lang}); ET.SubElement(tuv,'seg').text=val
    known.add(tuid); added+=1
ET.indent(tree,space='  '); tree.write(TM,encoding='utf-8',xml_declaration=True)
print(json.dumps({'row_records':len(allrows),'corrected_api_confirmed':len(confirmed_ids),'tmx_added':added,'tmx_total':len(body)},ensure_ascii=False))
