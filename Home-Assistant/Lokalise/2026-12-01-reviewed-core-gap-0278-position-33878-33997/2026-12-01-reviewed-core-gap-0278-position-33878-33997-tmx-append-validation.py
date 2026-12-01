import json,xml.etree.ElementTree as ET,html,hashlib
from pathlib import Path
repo=Path('.ha-batch214-tm-main/Home-Assistant');p=repo/'sv-home-assistant-core-lokalise-verified-canonical-2026-11-30.tmx';baseline=Path('.ha-uncovered-0278-tmx-before.tmx').read_text();manifest=json.load(open('.ha-uncovered-0278-tmx-manifest.json'))
root=ET.fromstring(baseline);units=root.findall('.//tu');existing={u.get('tuid') for u in units};assert len(existing)==len(units)
new=[x for x in manifest if 'lokalise:'+str(x['translation_id']) not in existing]
assert len(new)==48
blocks=[]
for x in new:
 def e(v):return html.escape(str(v),quote=False)
 tid='lokalise:'+str(x['translation_id'])
 blocks.append(f'''    <tu tuid="{tid}">
      <prop type="source">{e(x['key'])}</prop>
      <prop type="lokalise-key-id">{e(x['key_id'])}</prop>
      <prop type="lokalise-project-id">130246255a974bd3b5e8a1.51616605</prop>
      <prop type="verification-method">Lokalise API GET readback; reviewed against current Home Assistant Core source</prop>
      <prop type="status">reviewed-no-change</prop>
      <prop type="verified-date">2026-12-01</prop>
      <prop type="source-revision">45570187c1096169efe67aad1dcf0890aef6f935</prop>
      <tuv xml:lang="en"><seg>{e(x['en'])}</seg></tuv>
      <tuv xml:lang="sv"><seg>{e(x['sv'])}</seg></tuv>
    </tu>''')
updated=baseline.replace('  </body>','\n'.join(blocks)+'\n  </body>');assert updated.count('</body>')==1;p.write_text(updated)
r=ET.parse(p).getroot();units2=r.findall('.//tu');d={u.get('tuid'):u for u in units2};assert len(d)==len(units2)
for x in manifest:
 u=d['lokalise:'+str(x['translation_id'])];t={v.get('{http://www.w3.org/XML/1998/namespace}lang'):v.findtext('seg') for v in u.findall('tuv')};assert t=={'en':x['en'],'sv':x['sv']},(x['key'],t)
print('manifest',len(manifest),'previously exact',len(manifest)-len(new),'added',len(new),'total',len(units2),'unique',len(d),'sha256',hashlib.sha256(p.read_bytes()).hexdigest())
