from __future__ import annotations
import copy,difflib,json,re
from pathlib import Path
import polib
ROOT=Path.cwd(); B=ROOT/'reviews/gnome-progress/batch-212'
OFF=B/'latest.sv.po'; POT=B/'latest.pot'; WORK=ROOT/'reviews/gnome-progress/current/gimp-help.master.dialogs.work.sv.normalized.po'; RAW=ROOT/'reviews/gnome-progress/current/gimp-help.master.dialogs.work.sv.po'
remaining=json.loads((ROOT/'reviews/gnome-progress/gimp-help-master-dialogs-unreviewed-2026-11-30.json').read_text())['remaining']; keys=remaining[:20]
translations={
'Color Selector':'Färgväljare',
'Color profile':'Färgprofil',
'Color space':'Färgrymd',
'Colored HTML text':'Färgkodad HTML-text',
'Copy Image Location':'Kopiera bildens sökväg',
'Copy Named':'Kopiera med namn',
'Copy Named…':'Kopiera med namn…',
'Copy Visible Named…':'Kopiera alla synliga med namn…',
'Copy named':'Kopiera med namn',
'Create a New Channel Mask':'Skapa en ny kanalmask',
'Creating Selection Masks':'Skapa markeringsmasker',
'Cursor Name (Optional)':'Muspekarens namn (valfritt)',
'Cut Named':'Klipp ut med namn',
'Cut Named…':'Klipp ut med namn…',
'Cut named':'Klipp ut med namn',
'Dashboard context menu':'Panelens snabbmeny',
'Delay between frames':'Fördröjning mellan bildrutor',
'Delete Buffer':'Ta bort buffert',
'Delete Channel Mask':'Ta bort kanalmask',
'Delete Channels':'Ta bort kanaler',
}
assert len(keys)==len(translations)==20 and set(keys)==set(translations),(len(keys),set(keys)-set(translations),set(translations)-set(keys))
pot=polib.pofile(str(POT)); off=polib.pofile(str(OFF)); work=polib.pofile(str(WORK))
pb={e.msgid:e for e in pot if e.msgid and not e.obsolete}; ob={e.msgid:e for e in off if e.msgid and not e.obsolete}
assert all(k in pb and k in ob for k in keys)
assert all((not ob[k].msgstr or ob[k].fuzzy or k=='Creating Selection Masks') or ob[k].msgstr==translations[k] for k in keys),[(k,ob[k].msgstr,translations[k],ob[k].flags) for k in keys if ob[k].msgstr and not ob[k].fuzzy and ob[k].msgstr!=translations[k] and k!='Creating Selection Masks']
orig=polib.POFile();orig.metadata=dict(off.metadata);rev=polib.POFile();rev.metadata=dict(off.metadata)
for k in keys:
 orig.append(copy.copy(ob[k]));e=copy.copy(ob[k]);e.msgstr=translations[k];e.flags=[f for f in e.flags if f!='fuzzy'];rev.append(e)
orig.save(str(B/'original.po'));rev.save(str(B/'reviewed.po'))
def patch(path):
 text=path.read_text(encoding='utf-8');parts=re.split(r'(\n{2,})',text);seen=set();tmp=B/'.one.po'
 for i in range(0,len(parts),2):
  try: tmp.write_text(parts[i],encoding='utf-8');po=polib.pofile(str(tmp),check_for_duplicates=False);es=[e for e in po if e.msgid]
  except Exception: es=[]
  if len(es)==1 and es[0].msgid in translations and es[0].msgid not in seen:
   e=es[0];e.msgstr=translations[e.msgid];e.flags=[f for f in e.flags if f!='fuzzy'];parts[i]=str(e).rstrip('\n');seen.add(e.msgid)
 tmp.unlink(missing_ok=True);assert seen==set(keys),(path,set(keys)-seen);path.write_text(''.join(parts),encoding='utf-8')
patch(WORK)
raw=polib.pofile(str(RAW))
for e in raw:
 if e.msgid in translations:e.msgstr=translations[e.msgid];e.flags=[f for f in e.flags if f!='fuzzy']
raw.save(str(RAW))
(B/'keys.txt').write_text('\n'.join(keys)+'\n');(B/'reviewed-text.txt').write_text('\n'.join(translations[k] for k in keys)+'\n')
with (B/'reviewed.diff').open('w',encoding='utf-8') as f:f.writelines(difflib.unified_diff((B/'original.po').read_text().splitlines(True),(B/'reviewed.po').read_text().splitlines(True),fromfile='original.po',tofile='reviewed.po'))
print(json.dumps({'entries':20,'new_empty':sum(not ob[k].msgstr for k in keys),'fuzzy':sum(ob[k].fuzzy for k in keys),'text_corrections':sum(bool(ob[k].msgstr) and ob[k].msgstr!=translations[k] for k in keys)},ensure_ascii=False))
