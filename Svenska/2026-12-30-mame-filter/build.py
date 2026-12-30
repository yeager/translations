from pathlib import Path
import polib,json
p=Path(__file__).parent
raw=(p/'base.po').read_text()
a=polib.pofile(raw)
updates={'Not BIOS':'Inte BIOS-system','Save Supported':'Tillstånd kan sparas','Save Unsupported':'Tillstånd kan inte sparas'}
changes=[]
for key,new in updates.items():
 entries=[e for e in a if not e.obsolete and e.msgctxt=='machine-filter' and e.msgid==key]
 assert len(entries)==1
 old=entries[0].msgstr
 before=f'msgctxt "machine-filter"\nmsgid "{key}"\nmsgstr "{old}"'
 assert raw.count(before)==1
 raw=raw.replace(before,f'msgctxt "machine-filter"\nmsgid "{key}"\nmsgstr "{new}"')
 changes.append({'source':key,'before':old,'after':new})
(p/'sv.po').write_text(raw)
d=polib.POFile();d.metadata={'Project-Id-Version':'MAME','PO-Revision-Date':'2026-12-30 21:00+0000','Last-Translator':'Swedish team','Language-Team':'Swedish','MIME-Version':'1.0','Content-Type':'text/plain; charset=UTF-8','Content-Transfer-Encoding':'8bit','Language':'sv'}
for c in changes:d.append(polib.POEntry(msgctxt='machine-filter',msgid=c['source'],msgstr=c['after']))
d.save(str(p/'review.po'))
(p/'changes.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2)+'\n')
(p/'text.txt').write_text('\n'.join(c['after'] for c in changes)+'\n')
