import json,pathlib,polib
root=pathlib.Path(__file__).parent
workspace=root.parent
fix={
 'Requests a user may make back to back before the sustained rate applies.':
  'Antal förfrågningar en användare får göra direkt efter varandra innan gränsen för den löpande begärandefrekvensen börjar gälla.',
 'The number of processes of this name before and after the event.':
  'Antalet processer med detta namn före och efter händelsen.',
 "After this Admin Notification is sent, how long to suppress it before it can be sent again.  'Always Notify' sends every occurrence.":
  'Hur länge en administrativ avisering hålls tillbaka efter att den skickats innan den får skickas igen. ”Alltid avisera” skickar en avisering vid varje förekomst.',
 'After the Admin Notification is sent, how long it is suppressed before it can be sent again.':
  'Hur länge aviseringen hålls tillbaka efter att den skickats innan den får skickas igen.',
}
rows=[]
for file in sorted((workspace/'cacti-sv/remote-after').glob('*.po')):
 for e in polib.pofile(str(file)):
  if e.msgid in fix and not e.obsolete and not e.fuzzy:
   rows.append(dict(component=file.stem,source=e.msgid,before=e.msgstr,after=fix[e.msgid]))
assert len(rows)==len(fix)
(root/'changes.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
po=polib.POFile();po.metadata={'Content-Type':'text/plain; charset=UTF-8','Language':'sv'}
for r in rows:po.append(polib.POEntry(msgctxt=r['component'],msgid=r['source'],msgstr=r['after']))
po.save(str(root/'qa/catalog.po'))
(root/'qa/text.txt').write_text('\n'.join(r['after'] for r in rows)+'\n')
print('Reviewed active entries:',len(rows))
