import polib,json
p=polib.pofile('darktable-context-417.po')
d=polib.POFile();d.metadata=p.metadata.copy();log=[]
for e in p:
 before=e.msgstr
 if e.msgid=='3rd order anisotropy':
  assert before=='2:e ordningens anisotropi';e.msgstr='3:e ordningens anisotropi'
 elif e.msgid.startswith('diffusion speed of high-frequency wavelet layers'):
  assert 'lågfrekvent' in before;e.msgstr=before.replace('lågfrekvent','högfrekvent')
 if e.msgstr!=before:
  log.append({'source':e.msgid,'before':before,'after':e.msgstr})
  d.append(polib.POEntry(msgctxt=e.msgctxt,msgid=e.msgid,msgstr=e.msgstr))
assert len(log)==3
p.save('darktable-context-418.po');d.save('darktable-delta-418.po')
json.dump(log,open('darktable-semantic-418.json','w'),ensure_ascii=False,indent=2)
