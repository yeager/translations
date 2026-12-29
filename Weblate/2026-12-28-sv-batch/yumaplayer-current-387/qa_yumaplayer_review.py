import json,csv,re,polib,pathlib,subprocess,collections,xml.etree.ElementTree as ET
P=pathlib.Path
p=polib.pofile('yumaplayer-reviewed.po')
tm=json.loads(P('tm-all-consensus.json').read_text())
P('yumaplayer-review-tm.json').write_text(json.dumps([{'source':e.msgid,'translation':e.msgstr,'memory':tm[e.msgid]['sv']} for e in p if e.msgid in tm],ensure_ascii=False,indent=2))
terms={}
with open('/home/yeager/Dokument/ChatGPT/Ubuntu/gonnect-sv-review/swedish-foss-terminology/termbank-flat.csv') as f:
 for r in csv.DictReader(f):
  try:c=float(r.get('confidence',0))
  except ValueError:continue
  if c>=.99 and r.get('source') and r.get('canonical'):terms.setdefault(r['source'].casefold(),set()).add(r['canonical'])
h=[]
for e in p:
 words=re.findall(r'\w+',e.msgid.casefold())
 for n in range(1,4):
  for i in range(len(words)-n+1):
   t=' '.join(words[i:i+n])
   for v in terms.get(t,()):
    if len(t)>4 and v.casefold() not in e.msgstr.casefold():h.append({'index':e.msgctxt,'term':t,'canonical':v})
P('yumaplayer-review-terms.json').write_text(json.dumps(h,ensure_ascii=False,indent=2))
src=ET.parse('yumaplayer-upstream-strings.xml').getroot()
dst=ET.parse('yumaplayer-sv-upstream-draft.xml').getroot()
s={e.get('name'):e for e in src}
rx=re.compile(r'%(?:\d+\$)?[-+#0]*(?:\d+)?(?:\.\d+)?[a-zA-Z%]')
errors=[]
for e in dst:
 k=e.get('name'); assert k in s
 if e.tag=='string-array':
  assert ET.tostring(e).strip()==ET.tostring(s[k]).strip() or [x.text for x in e]==[x.text for x in s[k]]
  continue
 if e.tag=='string':
  if collections.Counter(rx.findall(e.text or ''))!=collections.Counter(rx.findall(s[k].text or '')):errors.append(k)
 else:
  source={x.get('quantity'):x.text or '' for x in s[k]}
  for x in e:
   q=x.get('quantity');a=source.get(q,source.get('other',''))
   if collections.Counter(rx.findall(x.text or ''))!=collections.Counter(rx.findall(a)):errors.append(k+':'+q)
print('TM',sum(e.msgid in tm for e in p),'terminologiförslag',len(h),'XML-platshållarfel',len(errors),errors[:20])
assert not errors
