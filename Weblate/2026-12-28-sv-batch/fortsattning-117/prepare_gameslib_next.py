import polib,json
p=polib.pofile('live-sources/abstract-play/gameslib/source.po')
d=dict(s.split('|',1) for s in open('gameslib-status.tsv').read().splitlines())
def flat(o,k=''):
 if isinstance(o,dict):
  for a,b in o.items():yield from flat(b,k+'.'+a if k else a)
 elif isinstance(o,str):yield k,o
live=dict(flat(json.load(open('gameslib-live.json'))))
out=polib.POFile();out.metadata=polib.pofile('gameslib-structured.po').metadata
for e in p:
 if live.get(e.msgctxt):continue
 t=e.msgid if e.msgctxt.startswith('names.') else d.get(e.msgid) if e.msgctxt.startswith(('status.','inputModes.')) else None
 if t is not None:out.append(polib.POEntry(msgctxt=e.msgctxt,msgid=e.msgid,msgstr=t))
out.save('gameslib-next.po');print(len(out))
