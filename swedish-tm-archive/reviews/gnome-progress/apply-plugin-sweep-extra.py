from pathlib import Path
import shutil, difflib
import polib
repo=Path('/home/yeager/Dokument/ChatGPT/l10n/github-sync/translations/GNOME-granskning')
items=[
 ('gnome-network-displays/master/po','gnome-network-displays.master.sv.reviewed.po',[
  ('Ett av följande kodekinstick krävs för ljudstöd.','En av följande insticksmoduler för kodek krävs för ljudstöd.'),
  ('Ett av följande kodekinstick krävs för videostöd.','En av följande insticksmoduler för kodek krävs för videostöd.')]),
 ('gnote/master/po','gnote.master.sv.reviewed.po',[
  ('Anteckningsinsticksinfon %s redan tillgänglig','Information om anteckningsinsticksmodulen %s finns redan'),
  ('Anteckningsinsticksinfon %s saknas','Information om anteckningsinsticksmodulen %s saknas')]),
 ('networkmanager-pptp/main/po','networkmanager-pptp.main.po.sv.reviewed.po',[
  ('kan inte erhålla namn för redigerarinstick: %s','kan inte hämta namnet på redigeringsinsticksmodulen: %s')]),
]
for rel,name,repls in items:
 d=repo/rel; po=d/name
 snap=d/(name+'.pre-insticksmodul-2026-11-29.po')
 if not snap.exists():shutil.copy2(po,snap)
 before=po.read_text(encoding='utf-8'); after=before
 for old,new in repls:
  if old not in after: raise SystemExit(f'missing {old!r} in {po}')
  after=after.replace(old,new)
 po.write_text(after,encoding='utf-8')
 parsed=polib.pofile(str(po),encoding='utf-8')
 print(rel, 'records=',len(parsed),'changes=',len(repls),'last-translator=', parsed.metadata.get('Last-Translator'))
 original_candidates=list(d.glob('*.original.po'))
 if not original_candidates: raise SystemExit(f'original missing {d}')
 original=original_candidates[0]
 reviewed_lines=po.read_text(encoding='utf-8').splitlines(keepends=True)
 original_lines=original.read_text(encoding='utf-8').splitlines(keepends=True)
 diff=''.join(difflib.unified_diff(original_lines,reviewed_lines,fromfile=original.name,tofile=po.name))
 candidates=list(d.glob('*.review.diff')) or list(d.glob('*.diff'))
 if candidates:(d/candidates[0].name).write_text(diff,encoding='utf-8')
 termdiff=''.join(difflib.unified_diff(snap.read_text(encoding='utf-8').splitlines(keepends=True),reviewed_lines,fromfile=snap.name,tofile=po.name))
 (d/(name.replace('.reviewed.po','.insticksmodul-correction.diff'))).write_text(termdiff,encoding='utf-8')
 catalog=polib.pofile(str(po),encoding='utf-8')
 for e in catalog:
  if e.msgid and any(new in e.msgstr for _,new in repls):
   assert e.msgstr.count('%s')==e.msgid.count('%s')
