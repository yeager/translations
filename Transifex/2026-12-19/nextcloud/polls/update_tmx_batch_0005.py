import json,pathlib,hashlib,html,xml.etree.ElementTree as ET
p=pathlib.Path('.work/keycloak-swedish-tm-main/projekt/sv-nextcloud.tmx');text=p.read_text(encoding='utf-8');d=json.load(open('.work/transifex-audit/nextcloud-polls/review-batch-0005.json'));root=ET.parse(p).getroot();tids={u.get('tuid') for u in root.iter('tu')};entries=[]
def prop(t,v):return f'<prop type="{t}">{html.escape(str(v),quote=False)}</prop>'
def tuv(lang,v):return f'<tuv xml:lang="{lang}"><seg>{html.escape(v,quote=False)}</seg></tuv>'
for row in d['rows']:
 for form in row['source']:
  source=row['source'][form];target=row['target'][form];tuid=row['translation_id']+':'+form
  if tuid in tids:raise SystemExit('duplicate TUID '+tuid)
  sh=hashlib.sha256(source.encode()).hexdigest();th=hashlib.sha256(target.encode()).hexdigest()
  entries.append('    <tu tuid="'+html.escape(tuid,quote=True)+'">'+prop('context','Nextcloud Polls')+prop('x-project','Nextcloud')+prop('x-resource','polls')+prop('x-transifex-id',row['translation_id'])+prop('x-resource-string-id',row['string_id'])+prop('x-review-status','reviewed')+prop('x-review-date','2026-12-19')+prop('x-form',form)+prop('x-source-hash',sh)+prop('x-target-hash',th)+tuv('en',source)+tuv('sv',target)+'</tu>')
text=text.replace('</body>','\n'.join(entries)+'\n  </body>');p.write_text(text,encoding='utf-8')
root=ET.parse(p).getroot();all_tus=[u for u in root.iter('tu') if u.get('tuid','').startswith('o:nextcloud:p:nextcloud:r:polls:')];ids=[u.get('tuid') for u in all_tus];assert len(ids)==len(set(ids));by={u.get('tuid'):u for u in all_tus}
for row in d['rows']:
 for form in row['source']:
  tuid=row['translation_id']+':'+form;u=by[tuid];props={x.get('type'):x.text for x in u.findall('prop')};lang={x.attrib.get('{http://www.w3.org/XML/1998/namespace}lang'):x.findtext('seg') for x in u.findall('tuv')}
  assert lang=={'en':row['source'][form],'sv':row['target'][form]};assert props['x-source-hash']==hashlib.sha256(lang['en'].encode()).hexdigest();assert props['x-target-hash']==hashlib.sha256(lang['sv'].encode()).hexdigest()
assert len(all_tus)==252,len(all_tus)
print('TMX valid; added',sum(len(r['target']) for r in d['rows']),'reviewed forms; 252 Polls forms total; no duplicate IDs.')
