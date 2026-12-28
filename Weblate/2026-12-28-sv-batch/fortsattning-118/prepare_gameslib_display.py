import polib,json
p=polib.pofile('live-sources/abstract-play/gameslib/source.po')
d=dict(s.split('|',1) for s in open('gameslib-display.tsv').read().splitlines())
live=json.load(open('gameslib-live.json'))
def flat(o,k=''):
 if isinstance(o,dict):
  for a,b in o.items():yield from flat(b,k+'.'+a if k else a)
 elif isinstance(o,str):yield k,o
v=dict(flat(live));out=polib.POFile();out.metadata=polib.pofile('gameslib-structured.po').metadata
for e in p:
 if e.msgctxt.startswith('displays.') and not v.get(e.msgctxt) and e.msgid != 'blocked_no' and e.msgid in d:out.append(polib.POEntry(msgctxt=e.msgctxt,msgid=e.msgid,msgstr=d[e.msgid]))
out.save('gameslib-display.po');print(len(out))
