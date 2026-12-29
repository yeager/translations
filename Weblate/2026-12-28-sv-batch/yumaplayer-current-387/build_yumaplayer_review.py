import json,pathlib,polib,xml.etree.ElementTree as ET,re,collections
P=pathlib.Path
src=polib.pofile('blocked-draft-input/yumaplayer/yumaplayer/source.po')
manifest=json.loads(P('blocked-draft-input/yumaplayer/yumaplayer/manifest.json').read_text())
rows=dict(l.split('|',1) for l in P('yumaplayer-manual.tsv').read_text().splitlines())
skip=set()
assert {int(k) for k in rows}==set(range(len(src)))-skip
for k in ('89','90'): rows[k]=src[int(k)].msgid
for k in ('131','132'): rows[k]=rows[k].replace('"',chr(92)+'"')
rx=re.compile(r'%(?:\d+\$)?[-+#0]*(?:\d+|\*)?(?:\.(?:\d+|\*))?(?:hh|ll|[hljztL])?[diuoxXfFeEgGaAcspn%]|\{[^{}]*\}|\\(?:n|u[0-9a-fA-F]{4})')
bad=[i for i,v in rows.items() if collections.Counter(rx.findall(src[int(i)].msgid))!=collections.Counter(rx.findall(v))]
assert not bad,bad
po=polib.POFile();po.metadata={'Language':'sv','Content-Type':'text/plain; charset=UTF-8'}
for i,e in enumerate(src):
 if str(i) in rows:po.append(polib.POEntry(msgctxt=str(i),msgid=e.msgid,msgstr=rows[str(i)],flags=['fuzzy']))
po.save('yumaplayer-reviewed.po')
root=ET.parse('yumaplayer-upstream-strings.xml').getroot()
bykey={e.get('name'):e for e in root}
exec(P('yumaplayer-current-data.py').read_text())
out=ET.Element('resources');missing=[]
for i,x in enumerate(manifest):
 key=x['path'][0];e=bykey.get(key)
 if e is None or e.tag!='string':continue
 if str(i) not in rows:missing.append(key);continue
 if (e.text or '')!=x['source']:
  assert i in override,(i,key,e.text)
 val=override.get(i,rows[str(i)])
 ET.SubElement(out,'string',{'name':key}).text=val
for key,val in new.items():
 assert key in bykey
 ET.SubElement(out,'string',{'name':key}).text=val
for key,(one,other) in pl.items():
 e=ET.SubElement(out,'plurals',{'name':key})
 if key!='n_selected':ET.SubElement(e,'item',{'quantity':'one'}).text=one
 ET.SubElement(e,'item',{'quantity':'other'}).text=other
# Preserve parser markers verbatim from the upstream source.
for key in ('community_label_markers','user_playlist_markers'):
 out.append(ET.fromstring(ET.tostring(bykey[key])))
ET.indent(out,space='    ')
ET.ElementTree(out).write('yumaplayer-sv-upstream-draft.xml',encoding='utf-8',xml_declaration=True)
P('yumaplayer-omissions.json').write_text(json.dumps({'not_translated_sensitive':missing,'parser_markers_preserved_from_source':['community_label_markers','user_playlist_markers']},ensure_ascii=False,indent=2))
assert len(ET.parse('yumaplayer-sv-upstream-draft.xml').getroot())==len(out)
print('Weblate-källa',len(po),'förslag, utelämnade',len(skip),'XML-resurser',len(out),'utelämnade aktuella',len(missing))
