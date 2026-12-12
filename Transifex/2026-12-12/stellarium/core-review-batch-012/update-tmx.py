import json,html,re,xml.etree.ElementTree as ET,shutil
from pathlib import Path
D=Path(__file__).parent; rows=json.loads((D/'candidates.json').read_text());TM=Path('/tmp/swedish-tm-stellarium-latest'); AR=Path('/tmp/translations-stellarium-clean/Transifex/2026-12-12/stellarium/core-review-batch-012')
def make(x):
 props=[f'<prop type="project">Stellarium</prop>',f'<prop type="resource">stellarium (master)</prop>',f'<prop type="context">{html.escape(x["context"])}</prop>',f'<prop type="key">{html.escape(x["source"])}</prop>','<prop type="verification-status">reviewed-and-read-back</prop>','<prop type="verified-date">2026-12-12</prop>',f'<prop type="review-comment">{html.escape(x["review_note"])}</prop>']
 if x['old_target']!=x['target']:props.append(f'<prop type="previous-target">{html.escape(x["old_target"])}</prop>')
 return '    <tu tuid="'+x['translation_id']+'">\n      '+'\n      '.join(props)+'\n      <tuv xml:lang="en"><seg>'+html.escape(x['source'])+'</seg></tuv>\n      <tuv xml:lang="sv"><seg>'+html.escape(x['target'])+'</seg></tuv>\n    </tu>'
new='\n'.join(make(x) for x in rows); ids={x['translation_id'] for x in rows};assert len(ids)==len(rows)
base=TM/'sv-transifex-reviewed.tmx';text=base.read_text(encoding='utf-8');header=text[:text.index('<body>')+len('<body>')]
batchdoc=header+'\n'+new+'\n  </body>\n</tmx>\n';batch=TM/'sv-transifex-stellarium-20261212-batch-012.tmx';batch.write_text(batchdoc,encoding='utf-8')
for p in [TM/'sv-transifex-reviewed.tmx',TM/'sv-stellarium.tmx']:
 t=p.read_text(encoding='utf-8');existing=set(re.findall(r'<tu\b[^>]*\btuid="([^"]+)"',t));dup=ids&existing
 if dup:raise RuntimeError('Duplicate IDs '+str(len(dup))+' in '+str(p))
 pos=t.rfind('</body>');assert pos>=0;t=t[:pos]+'\n'+new+'\n'+t[pos:];p.write_text('\n'.join(line.rstrip() for line in t.split('\n')),encoding='utf-8')
for p in [TM/'sv-transifex-reviewed.tmx',TM/'sv-stellarium.tmx',batch]:
 root=ET.parse(p).getroot();tu={u.get('tuid'):u for u in root.findall('./body/tu') if u.get('tuid')}
 if p==batch and len(tu)!=len(rows):raise RuntimeError('Batch TU count mismatch')
 for x in rows:
  u=tu.get(x['translation_id'])
  if p==batch or u:
   seg={v.get('{http://www.w3.org/XML/1998/namespace}lang'):v.findtext('seg') for v in u.findall('tuv')}
   if seg!={'en':x['source'],'sv':x['target']}:raise RuntimeError('TMX mismatch '+x['source'])
shutil.copy2(batch,AR/'stellarium-core-review-batch-012.tmx')
print('TMX updated and validated:',len(rows),'TUs')
