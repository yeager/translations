import json,html,re
from pathlib import Path
D=Path('/tmp/stellarium-core-work-20261211/batch-003')
rows=json.loads((D/'candidates.json').read_text())

def block(x,project,resource,dated=True):
    props=[]
    if project=='Stellarium': props.append('<prop type="project">Stellarium</prop>')
    else: props.append('<prop type="project">yeager:stellarium</prop>')
    if project=='Stellarium': props.append(f'<prop type="resource">{html.escape(resource)}</prop>')
    props += [f'<prop type="key">{html.escape(x["source"])}</prop>',
              '<prop type="verification-status">reviewed-and-read-back</prop>',
              '<prop type="verified-date">2026-12-11</prop>',
              f'<prop type="review-comment">{html.escape(x["review_note"])}</prop>']
    return '    <tu tuid="'+x['translation_id']+'">\n      '+'\n      '.join(props)+'\n      <tuv xml:lang="en"><seg>'+html.escape(x['source'])+'</seg></tuv>\n      <tuv xml:lang="sv"><seg>'+html.escape(x['target'])+'</seg></tuv>\n    </tu>'

def update(path,project,resource):
    text=path.read_text(encoding='utf-8')
    ids=re.findall(r'<tu\b[^>]*\btuid="([^"]+)"',text)
    if len(ids)!=len(set(ids)): raise RuntimeError(f'existing duplicate tuid in {path}')
    existing=set(ids)
    new=[x for x in rows if x['translation_id'] not in existing]
    if len(new)!=30: raise RuntimeError(f'{path}: expected 30 absent IDs, got {len(new)}')
    if not text.rstrip().endswith('</tmx>'): raise RuntimeError(f'bad TMX ending {path}')
    pos=text.rfind('</body>')
    if pos<0: raise RuntimeError(f'no body {path}')
    addition='\n'+'\n'.join(block(x,project,resource) for x in new)+'\n  '
    text=text[:pos]+addition+text[pos:]
    path.write_text(text,encoding='utf-8')
    # ensure well-formed XML and exact resulting identifiers/strings
    import xml.etree.ElementTree as ET
    root=ET.parse(path).getroot()
    alltu={tu.get('tuid'):tu for tu in root.findall('./body/tu') if tu.get('tuid')}
    for x in rows:
        tu=alltu.get(x['translation_id'])
        if tu is None: raise RuntimeError(f'missing ID {x["source"]} in {path}')
        segs={t.get('{http://www.w3.org/XML/1998/namespace}lang'):''.join(t.find('seg').itertext()) for t in tu.findall('tuv')}
        if segs.get('en')!=x['source'] or segs.get('sv')!=x['target']: raise RuntimeError(f'target mismatch {x["source"]} in {path}')
    print(path.name,'added',len(new),'records; parsed',len(root.findall('./body/tu')),'TUs')

TM=Path('/tmp/swedish-tm-stellarium-latest')
update(TM/'sv-transifex-reviewed.tmx','Stellarium','stellarium (master)')
update(TM/'sv-transifex-stellarium-20261211.tmx','Stellarium','stellarium (master)')
update(TM/'sv-stellarium.tmx','yeager:stellarium','stellarium (master)')
AR=Path('/tmp/translations-stellarium-clean/Transifex/2026-12-11/stellarium')
update(AR/'sv-transifex-stellarium-20261211.tmx','Stellarium','stellarium (master)')
