from pathlib import Path
import json,hashlib,difflib,polib,re
repo=Path('/home/yeager/Dokument/ChatGPT/.work-translations-gnome-20261127/repo')
g=repo/'GNOME-granskning'; d=g/'gimp-help/master/dialogs'
full=polib.pofile(str(d/'gimp-help.master.dialogs.sv.reviewed-current-2026-11-29.po'))
upstream=polib.pofile(str(d/'upstream-before-batch-92-2026-11-29.sv.po'))
# Progress diff compares the latest upstream catalog snapshot to the current local review.
(d/'progress.diff').write_text(''.join(difflib.unified_diff(upstream.__str__().splitlines(True),full.__str__().splitlines(True),fromfile='GNOME upstream sv PO (2026-11-29)',tofile='GNOME lokalt granskad sv PO (2026-11-29)')),encoding='utf-8')
active=[e for e in full if e.msgid and not e.obsolete]
tr=sum(bool(e.msgstr) and not e.fuzzy for e in active); fu=sum(e.fuzzy for e in active); empty=sum(not e.msgstr for e in active)
(d/'stats-current-2026-11-29.json').write_text(json.dumps({'active':len(active),'translated':tr,'fuzzy':fu,'untranslated':empty,'visible_untranslated':empty-62,'nontranslatable_image_metadata':62,'latest_pot_sha256':'c5aec982c9e18537036ffab48274bd10e8991e844cda46c00e298bf506665d71'},ensure_ascii=False,indent=2)+'\n')
readme=d/'README.md'; text=readme.read_text(encoding='utf8')
text += f'''\n\nBatch 92 granskade 31 poster om MNG-, JPEG XL- och JPEG-export; 30 nya svenska översättningar. Filändelsen `.jxl` behölls. Strukturkontroll och `l10n-lint` godkända (0 avvikelser, 0 fel, 0 varningar). Hunspell flaggade endast formatnamn, parametern `Compression/maxError`, kodarvärdet `squirrel` och filändelser; undantagen är manuellt kontrollerade och dokumenterade i `hunspell-undantag-batch-92.md`. Nu återstår {empty-62} synliga oöversatta strängar; 62 källmarkerade `@@image`-metadata lämnas tomma. Ingen GNOME-inskickning.\n'''
readme.write_text(text,encoding='utf8')
# Update index entry for this component.
idx=g/'index.json'; data=json.loads(idx.read_text(encoding='utf8'))
item=next(x for x in data['reviews'] if x.get('path')=='gimp-help/master/dialogs')
item['note']=f'Radgranskning pågår mot senaste POT (3 407 poster; SHA-256 c5aec982…). Damned Lies visar 271 översatta, 834 fuzzy och 2 302 oöversatta. Lokalt efter batch 92: {tr} översatta, {fu} fuzzy och {empty} tomma; {empty-62} synliga strängar återstår och 62 källmarkerade @@image-metadata lämnas oöversatta. Batch 92 granskade 31 poster och tillförde 30 nya översättningar; hittills 1 694 poster radgranskade, varav 1 525 nya och 132 fuzzy granskade (128 rättade, 4 godkända oförändrade). Strukturkontroll 0 avvikelser, l10n-lint 0 fel/varningar; Hunspell-undantag dokumenterade. Ingen GNOME-inskickning.'
item['changes']=1694; item['date']='2026-11-29'; item['pot_sha256']='c5aec982c9e18537036ffab48274bd10e8991e844cda46c00e298bf506665d71'; item['reviewed']='gimp-help.master.dialogs.sv.reviewed-current-2026-11-29.po'; item['diff']='progress.diff'
idx.write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
# Update Markdown inventory row.
md=g/'gnome-sv-inventory.md'; s=md.read_text(encoding='utf8')
lines=s.splitlines()
for i,line in enumerate(lines):
 if '| [gimp-help — GIMP User Manual]' in line or ('[gimp-help — GIMP User Manual]' in line and '/dialogs/' in line):
  pass
 if '/gimp-help/master/dialogs/sv/' in line:
  lines[i]=re.sub(r'\| 1663 \| Granskning pågår.*$',f'| 1694 | Granskning pågår (2026-11-29): senaste POT oförändrad (3 407 poster). Damned Lies: 271 översatta, 834 fuzzy, 2 302 oöversatta. Lokalt efter batch 92: {tr} översatta, {fu} fuzzy, {empty} tomma; {empty-62} synliga strängar återstår och 62 källmarkerade `@@image`-metadata lämnas tomma. Batch 92 granskade 31 poster och tillförde 30 nya. Hittills 1 694 granskade (1 525 nya; 132 fuzzy granskade: 128 rättade, 4 godkända). Strukturkontroll och l10n-lint: 0 fel/varningar. Hunspell-undantag dokumenterade. Ingen GNOME-inskickning. [original](gimp-help/master/dialogs/gimp-help.master.dialogs.sv.original-current-2026-11-28.po), [granskad](gimp-help/master/dialogs/gimp-help.master.dialogs.sv.reviewed-current-2026-11-29.po), [diff](gimp-help/master/dialogs/progress.diff), [notering](gimp-help/master/dialogs/README.md) |')
  break
md.write_text('\n'.join(lines)+'\n',encoding='utf8')
# Update matching HTML table row (single-line minified table).
html_path=g/'gnome-sv-inventory.html'; h=html_path.read_text(encoding='utf8')
rows=h.split('<tr')
for n,row in enumerate(rows):
 if 'gimp-help/master/dialogs/sv/' in row:
  row='<tr'+row
  row=re.sub(r'<td data-sort="\d+" data-key="changes">\d+</td>', '<td data-sort="1694" data-key="changes">1694</td>', row)
  old='Hittills 1 663 poster radgranskade: 1 495 nya översättningar; 132 fuzzy granskade (128 rättade, 4 godkända oförändrade).'
  row=row.replace(old,'Hittills 1 694 poster radgranskade: 1 525 nya översättningar; 132 fuzzy granskade (128 rättade, 4 godkända oförändrade).')
  row=row.replace('Lokalt efter batch 91: 1 934 översatta, 702 fuzzy och 771 tomma; 709 synliga strängar och 62 källmarkerade','Lokalt efter batch 92: 1 965 översatta, 702 fuzzy och 740 tomma; 678 synliga strängar och 62 källmarkerade')
  row=row.replace('Batch 91 granskade 31 poster och tillförde 28 nya översättningar.','Batch 92 granskade 31 poster och tillförde 30 nya översättningar.')
  rows[n]=row[3:]
  break
else: raise SystemExit('Could not find HTML inventory row')
h='<tr'.join(rows); html_path.write_text(h,encoding='utf8')
# Rebuild reviewed batch as non-identical source-target pairs for the GNOME TM.
batch=polib.pofile(str(d/'gimp-help-master-dialogs-2026-11-29-batch-92.po'))
tm=polib.POFile(); tm.metadata=batch.metadata.copy()
for e in batch:
 if e.msgid and e.msgstr and e.msgid!=e.msgstr:
  clone=polib.POEntry(msgid=e.msgid,msgstr=e.msgstr,comment='from gnome:gimp-help/master/dialogs')
  tm.append(clone)
assert len(tm)==30
out=d/'gimp-help-master-dialogs-2026-11-29-batch-92-tm.po'; tm.save(str(out))
print('updated inventory; tm pairs',len(tm),'local stats',tr,fu,empty,empty-62)
