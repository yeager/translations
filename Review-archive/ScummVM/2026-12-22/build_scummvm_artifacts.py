import json, re
from pathlib import Path
import polib
base=Path('translations-backup/ScummVM/2026-12-22')
# News full candidate and change-only delta from today's live snapshot.
b=base/'scummvm-website'
news=json.loads((b/'news-sv-reviewed-candidate-units.json').read_text())
old={x['context']:x for x in json.loads((b/'news-sv-units.json').read_text())}
src={x['context']:x for x in json.loads((b/'news-en-units.json').read_text())}
pot=polib.POFile()
pot.metadata={'Project-Id-Version':'ScummVM Website News','PO-Revision-Date':'2026-12-22 00:00+0000','Last-Translator':'Swedish translation review','Language-Team':'Swedish','Language':'sv','MIME-Version':'1.0','Content-Type':'text/plain; charset=UTF-8','Content-Transfer-Encoding':'8bit','Plural-Forms':'nplurals=2; plural=(n != 1);'}
for row in news:
 pot.append(polib.POEntry(msgid='\n'.join(row['source']),msgstr='\n'.join(row['target']),msgctxt=row['context']))
po_by_context={x.msgctxt:x for x in pot}
delta=polib.POFile(); delta.metadata=pot.metadata.copy()
for row in news:
 c=row['context']; entry=po_by_context[c]
 entry.msgstr='\n'.join(row['target'])
 if row.get('target') != old[c].get('target'):
  e=polib.POEntry(msgid=entry.msgid,msgstr=entry.msgstr,msgctxt=entry.msgctxt,occurrences=list(entry.occurrences),comment=entry.comment,tcomment=entry.tcomment,flags=list(entry.flags))
  delta.append(e)
pot.save(str(b/'news-sv-reviewed-candidate.po'))
delta.save(str(b/'news-sv-reviewed-delta.po'))
(b/'news-delta-reviewed.json').write_text(json.dumps([{'context':x.msgctxt,'source':x.msgid,'target':x.msgstr} for x in delta],ensure_ascii=False,indent=2)+'\n')
print('news delta',len(delta))
# Main component full candidate and delta, retaining the downloaded original header and catalog structure.
b=base/'scummvm'; raw=json.loads((b/'units-reviewed-delta.json').read_text())
entries=[]
for grp in ('empty','fuzzy'):
 for row in raw[grp]['results']:
  entries.append(row)
orig=polib.pofile(str(b/'scummvm-sv-before.po'))
orig_snapshot=polib.pofile(str(b/'scummvm-sv-before.po'))
source_po=polib.pofile(str(b/'scummvm-en-source.po'))
by_id={}
for e in source_po:
 by_id.setdefault(e.msgid,[]).append(e)
# Preserve original translations for all unrelated entries; translate only the 166 selected unit strings.
# Apply edited strings to the complete current Swedish catalog.
source_po=orig
for row in entries:
 msgid='\n'.join(row['source']); target='\n'.join(row['target'])
 matches=by_id.get(msgid,[])
 if not matches: raise SystemExit('No source PO match '+repr(msgid))
 for e in source_po:
  if e.msgid==msgid: e.msgstr=target; e.flags=[f for f in e.flags if f!='fuzzy']
# ScummVM's source catalog incorrectly marks literal GUI scale percentages as C format strings.
import re
for e in source_po:
 if re.fullmatch(r'\d+% - [A-Za-z][A-Za-z ]*', e.msgid) and 'c-format' in e.flags: e.flags.remove('c-format')
# Targeted punctuation/terminology fixes in unchanged rows found during review.
for e in source_po:
 if e.msgid == 'When Indy is on the right,': e.msgstr='När Indy står till höger,'
 if e.msgid == 'Use SFX subtitles (if subtitles are enabled).': e.msgstr='Använd SFX-undertexter (om undertexter är aktiverade).'
 if e.msgid == 'Play the MIDI soundtrack through the selected music device instead of the digital one': e.msgstr=e.msgstr.rstrip('.')
 if e.msgid.startswith('Show low-resolution graphics and text at exactly double size, instead of stretching them unevenly.') and e.msgstr.endswith('.'): e.msgstr=e.msgstr[:-1]
source_po.metadata=orig.metadata.copy()
source_po.save(str(b/'scummvm-sv-reviewed-candidate.po'))
# Delta is strictly translations changed from the downloaded current Swedish file.
delta=polib.POFile(); delta.metadata=orig.metadata.copy()
selected_msgids={'\n'.join(row['source']) for row in entries}
old_map={(e.msgctxt,e.msgid):e for e in orig_snapshot}
for e in source_po:
 old=old_map.get((e.msgctxt,e.msgid))
 if old is not None and (e.msgstr != old.msgstr or e.msgid in selected_msgids):
  d=polib.POEntry(msgid=e.msgid,msgstr=e.msgstr,msgctxt=e.msgctxt,occurrences=list(e.occurrences),comment=e.comment,tcomment=e.tcomment,flags=[f for f in e.flags if f not in ('fuzzy','c-format')])
  delta.append(d)
delta.save(str(b/'scummvm-reviewed-delta.po'))
print('main delta unit strings',len(entries),'delta PO rows',len(delta))
