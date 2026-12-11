import json,html,re,xml.etree.ElementTree as ET
from pathlib import Path
D=Path('/tmp/stellarium-core-work-20261211/batch-005'); rows=json.load(open(D/'candidates.json'))
TM=Path('/tmp/swedish-tm-stellarium-latest'); AR=Path('/tmp/translations-stellarium-clean/Transifex/2026-12-11/stellarium')
def make(x,project,resource):
 props=[f'<prop type="project">{project}</prop>']
 if resource:props.append(f'<prop type="resource">{html.escape(resource)}</prop>')
 props += [f'<prop type="key">{html.escape(x["source"])}</prop>',
  '<prop type="verification-status">reviewed-and-read-back</prop>','<prop type="verified-date">2026-12-11</prop>',
  f'<prop type="review-comment">{html.escape(x["review_note"])}</prop>']
 if x['old_target']!=x['target']:props.append(f'<prop type="previous-target">{html.escape(x["old_target"])}</prop>')
 return '    <tu tuid="'+x['translation_id']+'">\n      '+'\n      '.join(props)+'\n      <tuv xml:lang="en"><seg>'+html.escape(x['source'])+'</seg></tuv>\n      <tuv xml:lang="sv"><seg>'+html.escape(x['target'])+'</seg></tuv>\n    </tu>'
def update(p,project,resource):
 t=p.read_text(encoding='utf-8'); ids=set(re.findall(r'<tu\b[^>]*\btuid="([^"]+)"',t))
 if any(x['translation_id'] in ids for x in rows):raise RuntimeError('duplicate translated IDs in '+str(p))
 pos=t.rfind('</body>');assert pos>=0
 t=t[:pos]+'\n'+'\n'.join(make(x,project,resource) for x in rows)+'\n'+t[pos:]
 t='\n'.join(line.rstrip() for line in t.split('\n'));p.write_text(t,encoding='utf-8')
 root=ET.parse(p).getroot();alltu={u.get('tuid'):u for u in root.findall('./body/tu') if u.get('tuid')}
 for x in rows:
  u=alltu[x['translation_id']];seg={v.get('{http://www.w3.org/XML/1998/namespace}lang'):v.findtext('seg') for v in u.findall('tuv')}
  assert seg=={'en':x['source'],'sv':x['target']}
 print(p.name,'verified',len(rows),'new rows')
update(TM/'sv-transifex-reviewed.tmx','Stellarium','stellarium (master)')
update(TM/'sv-transifex-stellarium-20261211.tmx','Stellarium','stellarium (master)')
update(TM/'sv-stellarium.tmx','yeager:stellarium','stellarium (master)')
update(AR/'sv-transifex-stellarium-20261211.tmx','Stellarium','stellarium (master)')
