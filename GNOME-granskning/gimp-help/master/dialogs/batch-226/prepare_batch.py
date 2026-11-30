from pathlib import Path
import json,hashlib,shutil,difflib,re,xml.etree.ElementTree as ET
import polib
R=Path.cwd(); B=R/'reviews/gnome-progress/batch-226'
remaining_path=R/'reviews/gnome-progress/gimp-help-master-dialogs-unreviewed-2026-11-30.json'
remaining=json.loads(remaining_path.read_text())['remaining']; existing_batch=R/'reviews/gnome-progress/gimp-help-master-dialogs-2026-11-30-batch-226.po'; keys=[e.msgid for e in polib.pofile(str(existing_batch))] if existing_batch.exists() else remaining[:20]
assert len(keys)==20 and json.loads(remaining_path.read_text())['pot_sha256']==hashlib.sha256((B/'latest.pot').read_bytes()).hexdigest()
latest=polib.pofile(str(B/'latest.sv.po')); workpath=R/'reviews/gnome-progress/current/gimp-help.master.dialogs.work.sv.normalized.po'; work=polib.pofile(str(workpath))
source={e.msgid:e for e in latest if e.msgid and not e.obsolete}; original_entries={e.msgid:e for e in latest if e.msgid and not e.obsolete}; reviewed={e.msgid:e for e in work if e.msgid and not e.obsolete}
# These improvements remove redundancy and clarify the antecedent in the source translation.
overrides={
'The Channels Dialog consists of a list of color channels and the optional Alpha channel. Below that is a list of selection mask channels. A right-click in a channel list entry opens the <link linkend="gimp-channel-menu">channel context menu</link>.': 'Dialogrutan Kanaler innehåller en lista över färgkanaler och den valfria alfakanalen. Under den finns en lista över markeringsmaskkanaler. Högerklicka på en kanal i listan för att öppna <link linkend="gimp-channel-menu">snabbmenyn för kanalen</link>.',
'The Channels dialog is the main interface to edit, modify and manage your channels. Channels have a double usage. This is why the dialog is divided into two parts: the first part for color channels and the second part for <link linkend="gimp-channel-mask">selection masks</link>.': 'Dialogrutan Kanaler är huvudgränssnittet för att redigera och hantera kanaler. Kanaler används på två sätt. Därför är dialogrutan uppdelad i två delar: den första för färgkanaler och den andra för <link linkend="gimp-channel-mask">markeringsmasker</link>.',
'The History Dialog displays the list of the documents you have opened in previous sessions. It is more complete than the list you get with the <quote>Open Recent</quote> command.': 'Historikdialogrutan visar en lista över dokument som du har öppnat under tidigare sessioner. Den här listan är mer fullständig än den som visas med kommandot <quote>Öppna senaste</quote>.'
}
for s in keys:
 o=source[s]; w=reviewed[s]
 assert w.msgstr, s
 o.msgstr=w.msgstr
 if s in overrides:
  o.msgstr=overrides[s];w.msgstr=overrides[s]
 if 'fuzzy' in o.flags: o.flags.remove('fuzzy')
 if 'fuzzy' in w.flags: w.flags.remove('fuzzy')
# Work is updated only for reviewed entries.
work.save(str(workpath));work.save(str(R/'reviews/gnome-progress/current/gimp-help.master.dialogs.work.sv.po'))
sub=polib.POFile(); sub.metadata=latest.metadata.copy()
for s in keys: sub.append(source[s])
sub.save(str(B/'reviewed.po'))
fresh_original=polib.pofile(str(B/'latest.sv.po')); fresh_by={e.msgid:e for e in fresh_original if e.msgid and not e.obsolete}
orig=polib.POFile();orig.metadata=fresh_original.metadata.copy()
for s in keys: orig.append(fresh_by[s])
orig.save(str(B/'original.po'))
(B/'keys.txt').write_text('\n'.join(keys)+'\n')
(B/'reviewed-text.txt').write_text('\n'.join(source[s].msgstr for s in keys)+'\n')
(B/'source-files.txt').write_text('\n'.join(sorted({source[s].occurrences[0][0].split(':')[0] for s in keys}))+'\n')
(B/'reviewed.diff').write_text(''.join(difflib.unified_diff((B/'original.po').read_text().splitlines(True),(B/'reviewed.po').read_text().splitlines(True),fromfile='latest.sv.po (selected 20)',tofile='reviewed.po (batch 226)')))
(B/'fetch-info.json').write_text(json.dumps({'pot_url':'https://l10n.gnome.org/POT/gimp-help.master/docs/dialogs.master.pot','pot_sha256':hashlib.sha256((B/'latest.pot').read_bytes()).hexdigest(),'po_url':'https://l10n.gnome.org/POT/gimp-help.master/docs/dialogs.master.sv.po','po_sha256':hashlib.sha256((B/'latest.sv.po').read_bytes()).hexdigest(),'activity_url':'https://l10n.gnome.org/vertimus/gimp-help/master/dialogs/sv/','activity_sha256':hashlib.sha256((B/'activity.html').read_bytes()).hexdigest(),'activity_stats':{'translated':271,'fuzzy':834,'untranslated':2302,'total':3407},'upstream_commit':json.loads((B/'upstream-branch.json').read_text())['sha']},ensure_ascii=False,indent=2)+'\n')
# TM: refresh exact source pairs where review explicitly improves the existing candidate.
tmfile=R/'sv-gnome.tmx';tree=ET.parse(tmfile);root=tree.getroot();updates=0;hits=0
for tu in root.findall('.//tu'):
 vals={x.get('{http://www.w3.org/XML/1998/namespace}lang'):x for x in tu.findall('tuv')}; en=vals.get('en');sv=vals.get('sv')
 if en is None or sv is None: continue
 src=''.join(en.find('seg').itertext());
 if src in keys:
  hits+=1; dst=source[src].msgstr; seg=sv.find('seg'); old=''.join(seg.itertext())
  if old!=dst: seg.text=dst;updates+=1
assert hits==21,(hits,updates)
tree.write(tmfile,encoding='utf-8',xml_declaration=True)
manifest_path=R/'gnome-reviewed-manifest.json';manifest=json.loads(manifest_path.read_text());manifest['generated_at']='2026-11-30T00:00:00+00:00'
if 'batch 226' not in manifest['note']:
 manifest['updated_reviewed_pairs']=manifest.get('updated_reviewed_pairs',0)+4
 manifest['note']+=' GNOME gimp-help master/dialogs batch 226 reviewed 20 current-POT source strings; 4 exact TM pairs were improved.'
manifest_path.write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'entries':len(keys),'tm_exact_hits':hits,'tm_entries_updated':updates,'updated_translations':len(overrides)},ensure_ascii=False))
