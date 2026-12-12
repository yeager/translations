import json,html,re,xml.etree.ElementTree as ET
from pathlib import Path
D=Path(__file__).parent;tm=Path('/home/yeager/Dokument/ChatGPT/l10n/.work-swedish-tm-main-20261208')
core={x['translation_id']:x for x in json.loads((D/'stellarium-core-review-batch-20261212-api-readback.json').read_text())};cc={x['translation_id']:x for x in json.loads((D/'reviewed-core-candidates.json').read_text())};pf={x['translation_id']:x for x in json.loads((D/'planetary-features-batch-021-api-readback.json').read_text())};pc={x['id']:x for x in json.loads((D/'planetary-features-batch-021-candidates.json').read_text())}
pf22={x['translation_id']:x for x in json.loads((D/'planetary-features-batch-022-api-readback.json').read_text())};pc22={x['id']:x for x in json.loads((D/'planetary-features-batch-022-candidates.json').read_text())}
pf23={x['translation_id']:x for x in json.loads((D/'planetary-features-batch-023-api-readback.json').read_text())};pc23={x['id']:x for x in json.loads((D/'planetary-features-batch-023-candidates.json').read_text())}
pf24={x['translation_id']:x for x in json.loads((D/'planetary-features-batch-024-api-readback.json').read_text())};pc24={x['id']:x for x in json.loads((D/'planetary-features-batch-024-candidates.json').read_text())}
pf25={x['translation_id']:x for x in json.loads((D/'planetary-features-batch-025-api-readback.json').read_text())};pc25={x['id']:x for x in json.loads((D/'planetary-features-batch-025-candidates.json').read_text())}
pf26={x['translation_id']:x for x in json.loads((D/'planetary-features-batch-026-api-readback.json').read_text())};pc26={x['id']:x for x in json.loads((D/'planetary-features-batch-026-candidates.json').read_text())}
def esc(x):return html.escape(x or '',quote=False)
def unit(tuid,resource,source,target,context=''):
 out=[f'    <tu tuid="{esc(tuid)}">','      <prop type="project">Stellarium</prop>',f'      <prop type="resource">{esc(resource)}</prop>']
 if context:out.append(f'      <prop type="context">{esc(context)}</prop>')
 out += [f'      <prop type="key">{esc(source)}</prop>','      <prop type="verification-status">reviewed-and-read-back</prop>','      <prop type="verified-date">2026-12-12</prop>',f'      <tuv xml:lang="en"><seg>{esc(source)}</seg></tuv>',f'      <tuv xml:lang="sv"><seg>{esc(target)}</seg></tuv>','    </tu>']
 return '\n'.join(out)+'\n'
new={}
for rid,a in cc.items():new[rid]=unit(rid,'stellarium (master)',a['source_forms'].get('other',''),core[rid]['target_forms'].get('other',''),a.get('context',''))
for rid,a in pc.items():new[rid]=unit(rid,'planetary-features (master)',a['source'],pf[rid]['target_forms'].get('other',''),a.get('context',''))
for rid,a in pc22.items():new[rid]=unit(rid,'planetary-features (master)',a['source'],pf22[rid]['target_forms'].get('other',''),a.get('context',''))
for rid,a in pc23.items():new[rid]=unit(rid,'planetary-features (master)',a['source'],pf23[rid]['target_forms'].get('other',''),a.get('context',''))
for rid,a in pc24.items():new[rid]=unit(rid,'planetary-features (master)',a['source'],pf24[rid]['target_forms'].get('other',''),a.get('context',''))
for rid,a in pc25.items():new[rid]=unit(rid,'planetary-features (master)',a['source'],pf25[rid]['target_forms'].get('other',''),a.get('context',''))
for rid,a in pc26.items():new[rid]=unit(rid,'planetary-features (master)',a['source'],pf26[rid]['target_forms'].get('other',''),a.get('context',''))
for name in ['sv-transifex-stellarium-20261212.tmx','sv-transifex-reviewed.tmx']:
 p=tm/name;text=p.read_text();assert text.count('</body>')==1
 existing=set(re.findall(r'<tu tuid="([^"]+)"',text));added=updated=0
 for k,v in new.items():
  if k not in existing:text=text.replace('</body>',v+'</body>',1);added+=1;continue
  pattern=r'(<tu tuid="'+re.escape(k)+r'">)(.*?)(</tu>)'
  def upd(m):
   block=m.group(2);sv=re.search(r'<tuv xml:lang="sv">.*?</tuv>',block,re.S);nsv=re.search(r'<tuv xml:lang="sv">.*?</tuv>',v,re.S).group(0)
   if sv:block=block[:sv.start()]+nsv+block[sv.end():]
   block=re.sub(r'<prop type="verified-date">.*?</prop>','<prop type="verified-date">2026-12-12</prop>',block)
   if '<prop type="verification-status">' in block:block=re.sub(r'<prop type="verification-status">.*?</prop>','<prop type="verification-status">reviewed-and-read-back</prop>',block)
   return m.group(1)+block+m.group(3)
  text,n=re.subn(pattern,upd,text,count=1,flags=re.S);updated+=n
 p.write_text(text);ET.parse(p);print(name,'added',added,'updated',updated,'XML valid')
