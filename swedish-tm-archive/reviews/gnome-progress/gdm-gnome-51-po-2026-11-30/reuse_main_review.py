import json,polib,re
from pathlib import Path
D=Path(__file__).parent
base=polib.pofile('/home/yeager/.codex/worktrees/gnome-archive-push/translations/GNOME-granskning/gdm/main/po/gdm.main.sv.reviewed.po')
cur=polib.pofile(str(D/'latest.sv.po')); bm={(m.msgctxt,m.msgid):m.msgstr for m in base if m.msgid and not m.obsolete};cm={(m.msgctxt,m.msgid):m for m in cur if m.msgid and not m.obsolete}
changes={k:bm[k] for k,m in cm.items() if k in bm and bm[k]!=m.msgstr}
raw=(D/'latest.sv.po').read_text(encoding='utf-8');blocks=re.split(r'(?<=\n)\n',raw)
def key(b):
 lines=b.splitlines();ctx=[];ident=[];mode=None
 for line in lines:
  if line.startswith('msgctxt '):mode='ctx';ctx=[line[8:]]
  elif line.startswith('msgid '):mode='id';ident=[line[6:]]
  elif line.startswith('msgstr '):mode=None
  elif line.startswith('"') and mode:(ctx if mode=='ctx' else ident).append(line)
 def val(xs):return ''.join(json.loads(x) for x in xs)
 return (val(ctx) if ctx else None,val(ident))
def enc(s):
 parts=[];c=''
 for w in s.split(' '):
  if not c:c=w
  elif len(c)+1+len(w)<=68:c+=' '+w
  else:parts.append(c);c=' '+w
 if c:parts.append(c)
 return '\n'.join(['msgstr '+json.dumps(parts[0],ensure_ascii=False)]+[json.dumps(x,ensure_ascii=False) for x in parts[1:]])
out=[];n=0
for b in blocks:
 if b.strip():
  k=key(b)
  if k in changes:
   b2=re.sub(r'^msgstr(?:\[[0-9]+\])? "(?:\\.|[^"\\])*"(?:\n"(?:\\.|[^"\\])*"?)*',lambda m:enc(changes[k]),b,count=1,flags=re.M)
   if b2==b:raise SystemExit('replacement failed '+repr(k))
   b=b2;n+=1
 out.append(b)
r=''.join(out).replace('"PO-Revision-Date: 2026-02-25 12:13+0100\\n"','"PO-Revision-Date: 2026-11-30 02:23+0100\\n"').replace('"Last-Translator: Anders Jonsson <anders.jonsson@norsjovallen.se>\\n"','"Last-Translator: Daniel Nylander <gnome@danielnylander.se>\\n"')
(D/'reviewed.sv.po').write_text(r,encoding='utf-8');print('reused',n,'recent main fixes')
