from pathlib import Path
from xml.sax.saxutils import escape
import hashlib, json
import polib
from lxml import etree
base=Path('/home/yeager/Dokument/ChatGPT/l10n/translations/GNOME-granskning/gimp-help/master/menus~colors')
tmx=Path('/home/yeager/Dokument/ChatGPT/l10n/work-gnome-20261202/publish-translations/github-swedish-tm-main-update/sv-gnome.tmx')
project='gnome:reviewed/gimp-help/master/menus~colors'
context='GNOME catalog: gimp-help/master/menus~colors'
po=polib.pofile(str(base/'gimp-help.master.menus-colors.sv.reviewed-2026-12-03.po'))
entries=[e for e in po if e.msgid and e.msgstr and not e.msgid.startswith('@@image:') and not e.fuzzy and not e.obsolete]
if len(entries)!=497 or len({e.msgid for e in entries})!=497: raise SystemExit(f'Expected 497 unique visible pairs; got {len(entries)}')
data=tmx.read_bytes()
marker=b'</body>'
if data.count(marker)!=1: raise SystemExit('TMX body close not unique')
# Confirm there are no existing units for this component in the untouched baseline.
root=etree.parse(str(tmx),etree.XMLParser(remove_blank_text=False)).getroot()
for tu in root.xpath('./body/tu'):
    if any(p.get('type')=='project' and p.text==project for p in tu.findall('prop')):
        raise SystemExit('Existing component entries found; reconcile them explicitly before appending')
units=[]
for e in entries:
    units.append('    <tu>\n'
      f'      <prop type="project">{escape(project)}</prop>\n'
      f'      <prop type="context">{escape(context)}</prop>\n'
      f'      <tuv xml:lang="en"><seg>{escape(e.msgid)}</seg></tuv>\n'
      f'      <tuv xml:lang="sv"><seg>{escape(e.msgstr)}</seg></tuv>\n'
      '    </tu>\n')
insert=''.join(units).encode('utf-8')
idx=data.index(marker)
tmx.write_bytes(data[:idx]+insert+data[idx:])
check=etree.parse(str(tmx),etree.XMLParser(remove_blank_text=False)).getroot()
assert check.tag=='tmx'
final=[tu for tu in check.xpath('./body/tu') if any(p.get('type')=='project' and p.text==project for p in tu.findall('prop'))]
assert len(final)==497
report={'component':project,'reviewed_user_visible_pairs':len(entries),'added':len(entries),'updated_to_final_review':0,'unchanged':0,'component_tm_units_after_sync':len(final),'tmx_sha256':hashlib.sha256(tmx.read_bytes()).hexdigest()}
(base/'gnome-tm-final-sync-2026-12-03.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
print(json.dumps(report,ensure_ascii=False))
