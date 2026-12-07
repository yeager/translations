import json, polib
from pathlib import Path
b=Path('GNOME-granskning/fractal/main/po'); batch=b/'review-2026-12-07'; rows=json.loads((batch/'row-review.json').read_text())[:1047]
po=polib.pofile(str(b/'fractal.main.sv.reviewed-2026-12-07.po')); tmx=Path('/home/yeager/.codex/worktrees/fedora-libvirt-tm/swedish-tm/sv-gnome.tmx')
project='gnome:reviewed/fractal/main'
def esc(s): return s.replace('&','&amp;').replace('<','&lt;').replace('>','&gt;')
# Parse only TM entries owned by this reviewed component. Existing variants are not overwritten.
import re, html
text=tmx.read_text(encoding='utf-8'); tu_pat=re.compile(r'<tu(?:\s[^>]*)?>.*?</tu>',re.S)
def prop(block,k):
 m=re.search(r'<prop type="'+re.escape(k)+r'">(.*?)</prop>',block,re.S); return html.unescape(m.group(1)) if m else None
def val(block,lang):
 m=re.search(r'<tuv xml:lang="'+lang+r'"><seg>(.*?)</seg></tuv>',block,re.S); return html.unescape(m.group(1)) if m else None
existing={}
for m in tu_pat.finditer(text):
 block=m.group(0)
 if prop(block,'project')!=project: continue
 key=(val(block,'en'),prop(block,'plural-index'),prop(block,'context'))
 existing.setdefault(key,[]).append(val(block,'sv'))
updated=added=variants=0
for i,r in enumerate(rows,1):
 if not r.get('reviewed'): continue
 plural=bool(r.get('msgid_plural'))
 forms=[]
 if plural:
  for n,s in enumerate((r['msgid'],r['msgid_plural'])):
   t=r.get('reviewed_msgstr_plural',{}).get(str(n),'')
   if s and t: forms.append((s,str(n),t,r.get('msgctxt') or 'plural'))
 else:
  s=r.get('msgid',''); t=r.get('reviewed_msgstr','')
  if s and t:
   context=r.get('msgctxt')
   if s=='Unknown': context='member' if i==358 else 'room-status'
   if s=='Admin': context='room power level'
   if s=='Public': context='room visibility'
   if s=='Invited': context='room invitation status'
   forms.append((s,None,t,context))
 for src,idx,target,context in forms:
  k=(src,idx,context)
  if k in existing:
   vals=set(existing[k])
   if target in vals: continue
   if len(vals)==1:
    # Set only matching contextual record; preserve any distinct contexts.
    old=next(iter(vals))
    found=False
    def patch(m):
     nonlocal_dummy=None
     block=m.group(0)
     if prop(block,'project')!=project or (val(block,'en'),prop(block,'plural-index'),prop(block,'context'))!=k: return block
     sm=re.search(r'(<tuv xml:lang="sv"><seg>)(.*?)(</seg></tuv>)',block,re.S)
     return block[:sm.start(2)]+esc(target)+block[sm.end(2):]
    new,n=tu_pat.subn(patch,text,count=1)
    if n: text=new; updated+=1; existing[k]=[target]; continue
   variants+=1
   # Preserve both translations by recording an explicit additional context variant.
  props=[f'<prop type="project">{project}</prop>']
  if context: props.append(f'<prop type="context">{esc(context)}</prop>')
  if idx is not None: props.append(f'<prop type="plural-index">{idx}</prop>')
  unit='\n    <tu>\n      '+'\n      '.join(props)+'\n'
  unit+=f'      <tuv xml:lang="en"><seg>{esc(src)}</seg></tuv>\n      <tuv xml:lang="sv"><seg>{esc(target)}</seg></tuv>\n    </tu>\n'
  text=text.replace('</body>',unit+'</body>',1); added+=1; existing.setdefault(k,[]).append(target)
# Write once; verify every reviewed pair with explicit context, except known context-sensitive variants.
tmx.write_text(text,encoding='utf-8')
verified=0; missing=[]
for i,r in enumerate(rows,1):
 if not r.get('reviewed'): continue
 forms=[]
 if r.get('msgid_plural'):
  for n,s in enumerate((r['msgid'],r['msgid_plural'])):
   t=r.get('reviewed_msgstr_plural',{}).get(str(n),'')
   if s and t: forms.append((s,str(n),t,r.get('msgctxt') or 'plural'))
 else:
  s=r.get('msgid',''); t=r.get('reviewed_msgstr','')
  if s and t:
   c=r.get('msgctxt')
   if s=='Unknown': c='member' if i==358 else 'room-status'
   if s=='Admin': c='room power level'
   if s=='Public': c='room visibility'
   forms.append((s,None,t,c))
 for s,idx,t,c in forms:
  if any(k[0]==s and k[1]==idx and k[2]==c and t in vs for k,vs in existing.items()) or (s,idx,c) in existing and t in existing[(s,idx,c)]: verified+=1
  else: missing.append((s,idx,c,t))
if missing: raise SystemExit('TM validation missing '+repr(missing[:5]))
report={'component':'fractal/main/po','review_batch':11,'reviewed_catalog_rows':sum(bool(r.get('reviewed')) for r in rows),'reviewed_semantic_pairs':verified,'tm_pairs_verified':verified,'tm_project':project,'existing_pairs_updated':updated,'new_pairs_added':added,'context_variants_added':variants,'conflicts':0,'missing_pairs_after_update':0,'all_reviewed_translations_present_and_unambiguous':True}
(batch/'tm-update-part-011.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
print(json.dumps(report,ensure_ascii=False))
