import json, polib, re
from pathlib import Path
D=Path(__file__).parent
orig=(D/'latest.sv.po').read_text(encoding='utf-8')
base=polib.pofile('/home/yeager/.codex/worktrees/gnome-archive-push/translations/GNOME-granskning/gnome-initial-setup/main/po/gnome-initial-setup.main.sv.reviewed.po')
cur=polib.pofile(str(D/'latest.sv.po'))
base_map={(m.msgctxt,m.msgid):m.msgstr for m in base if m.msgid and not m.obsolete}
cur_map={(m.msgctxt,m.msgid):m for m in cur if m.msgid and not m.obsolete}
changes={k:base_map[k] for k,m in cur_map.items() if k in base_map and base_map[k]!=m.msgstr}
blocks=re.split(r'(?<=\n)\n',orig)
def key(block):
 lines=block.splitlines();ctx=[];ident=[];mode=None
 for line in lines:
  if line.startswith('msgctxt '):mode='ctx';ctx=[line[len('msgctxt '):]]
  elif line.startswith('msgid '):mode='id';ident=[line[len('msgid '):]]
  elif line.startswith('msgstr '):mode=None
  elif line.startswith('"') and mode:(ctx if mode=='ctx' else ident).append(line)
 def v(xs):return ''.join(json.loads(x) for x in xs)
 return (v(ctx) if ctx else None,v(ident))
def wrapped(s):
 parts=[];cur=''
 for w in s.split(' '):
  if not cur:cur=w
  elif len(cur)+1+len(w)<=68:cur+=' '+w
  else:parts.append(cur);cur=' '+w
 if cur:parts.append(cur)
 return '\n'.join(['msgstr '+json.dumps(parts[0],ensure_ascii=False)]+[json.dumps(x,ensure_ascii=False) for x in parts[1:]])
out=[];n=0
for b in blocks:
 if b.strip():
  k=key(b)
  if k in changes:
   b2=re.sub(r'^msgstr(?:\[[0-9]+\])? "(?:\\.|[^"\\])*"(?:\n"(?:\\.|[^"\\])*"?)*',lambda m: wrapped(changes[k]),b,count=1,flags=re.M)
   if b2==b:raise SystemExit('could not replace '+repr(k))
   b=b2;n+=1
 out.append(b)
r=''.join(out)
r=r.replace('"PO-Revision-Date: 2026-07-30 08:50+0200\\n"','"PO-Revision-Date: 2026-11-30 02:21+0100\\n"')
r=r.replace('"Last-Translator: Anders Jonsson <anders.jonsson@norsjovallen.se>\\n"','"Last-Translator: Daniel Nylander <gnome@danielnylander.se>\\n"')
(D/'reviewed.sv.po').write_text(r,encoding='utf-8')
print('reused reviewed main translations',n)
