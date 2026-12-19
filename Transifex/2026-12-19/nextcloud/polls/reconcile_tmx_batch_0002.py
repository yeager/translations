import json,pathlib,hashlib,html,re,xml.etree.ElementTree as ET
p=pathlib.Path('.work/keycloak-swedish-tm-main/projekt/sv-nextcloud.tmx');d=json.load(open('.work/transifex-audit/nextcloud-polls/review-batch-0002.json'));text=p.read_text(encoding='utf-8')
for row in d['rows']:
 tuid=row['translation_id']+':other';needle='<tu tuid="'+html.escape(tuid,quote=True)+'"';start=text.find(needle)
 if start<0:raise SystemExit('Missing TUID '+tuid)
 end=text.find('</tu>',start)+5
 if end<5:raise SystemExit('Unclosed TUID '+tuid)
 block=text[start:end];target=row['target']['other'];source=row['source']['other']
 block,n=re.subn(r'<prop type="x-target-hash">.*?</prop>',f'<prop type="x-target-hash">{hashlib.sha256(target.encode()).hexdigest()}</prop>',block,count=1)
 if n!=1:raise SystemExit('Missing target hash '+tuid)
 block,n=re.subn(r'(<tuv xml:lang="sv"><seg>).*?(</seg></tuv>)',lambda m:m.group(1)+html.escape(target,quote=False)+m.group(2),block,count=1)
 if n!=1:raise SystemExit('Missing Swedish target '+tuid)
 text=text[:start]+block+text[end:]
p.write_text(text,encoding='utf-8');root=ET.parse(p).getroot();all_tus=[u for u in root.iter('tu') if u.get('tuid','').startswith('o:nextcloud:p:nextcloud:r:polls:')];tids=[u.get('tuid') for u in all_tus];assert len(tids)==len(set(tids));by={u.get('tuid'):u for u in all_tus}
for row in d['rows']:
 u=by[row['translation_id']+':other'];props={x.get('type'):x.text for x in u.findall('prop')};lang={x.attrib.get('{http://www.w3.org/XML/1998/namespace}lang'):x.findtext('seg') for x in u.findall('tuv')}
 assert lang=={'en':row['source']['other'],'sv':row['target']['other']};assert props['x-source-hash']==hashlib.sha256(lang['en'].encode()).hexdigest();assert props['x-target-hash']==hashlib.sha256(lang['sv'].encode()).hexdigest()
assert len(all_tus)==101,len(all_tus)
print('TMX reconciliation passed: 50 batch-2 forms, 101 total Polls forms, no duplicates.')
