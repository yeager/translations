import json,re,xml.etree.ElementTree as ET
from collections import Counter
from pathlib import Path
D=Path(__file__).parent
rows=json.loads((D/'reviewed-rows.json').read_text())
old=json.loads(Path('translations-ha164/Transifex/2026-12-07/Deepin-Graphics-Driver-Manager/reviewed-rows.json').read_text())
old_by={r['id']:r for r in old}; matched=[r for r in rows if r['id'] in old_by]
assert len(rows)==54 and len(matched)==43
for r in rows:
 assert Counter(re.findall(r'%\d+',r['source']))==Counter(re.findall(r'%\d+',r['target'])),(r['source'],r['target'])
changes=[{'id':r['id'],'source':r['source'],'previous_proposal':old_by[r['id']]['target'],'reviewed_target':r['target']} for r in matched if old_by[r['id']]['target']!=r['target']]
(D/'prior-proposal-diff.json').write_text(json.dumps({'prior_proposals_matched':len(matched),'revised_targets':changes,'newly_covered_rows':len(rows)-len(matched)},ensure_ascii=False,indent=2)+'\n')
status=json.loads((D/'project-status.json').read_text());status.update({'publication':'not-submitted','publication_reason':'Transifex API reports archived=true.','api_write_attempted':False,'reviewed_rows':54,'untranslated_after_local_review':0,'untranslated_in_transifex':54,'reviewed_in_transifex':0})
(D/'publication-status.json').write_text(json.dumps(status,ensure_ascii=False,indent=2)+'\n')
root=ET.Element('tmx',{'version':'1.4'});ET.SubElement(root,'header',{'creationtool':'Codex localization review','creationtoolversion':'1','segtype':'sentence','o-tmf':'unknown','adminlang':'sv','srclang':'en','datatype':'PlainText'});body=ET.SubElement(root,'body')
for r in rows:
 tu=ET.SubElement(body,'tu')
 for typ,val in [('project','Deepin Graphics Driver Manager'),('transifex-id',r['id']),('resource',r['resource']),('context',str(r.get('context') or '')),('review-status','reviewed-locally-unpublished')]:ET.SubElement(tu,'prop',{'type':typ}).text=val
 for lang,text in [('en',r['source']),('sv',r['target'])]:
  tuv=ET.SubElement(tu,'tuv',{'{http://www.w3.org/XML/1998/namespace}lang':lang});ET.SubElement(tuv,'seg').text=text
ET.indent(root,space='  ');ET.ElementTree(root).write(D/'deepin-graphics-driver-manager-reviewed.sv.tmx',encoding='utf-8',xml_declaration=True)
assert len(ET.parse(D/'deepin-graphics-driver-manager-reviewed.sv.tmx').getroot().find('body'))==54
lint=json.loads((D/'l10n-lint.json').read_text())
report=f'''# Deepin Graphics Driver Manager – svensk radgranskning

- API-snapshot: 54 strängar i fyra resurser; alla 54 svenska värden var tomma. Projektet har `archived=true`.
- Alla 54 strängar har radgranskats och fått svensk text lokalt. Samtliga 43 rader i det äldre förslaget återfanns med samma Transifex-ID och oförändrade källtexter; dessa förslag återanvändes och språkgranskades. Ytterligare 11 rader täcktes nu.
- Översättningarna finns i `deepin-graphics-driver-manager-reviewed.sv.po`; 54 kontextbevarande poster finns i `deepin-graphics-driver-manager-reviewed.sv.tmx`.
- Transifex-skrivning gjordes inte eftersom projektet är arkiverat. Servern har därför fortfarande 54 tomma poster och 0 granskade flaggor. Katalogen är lokalt granskad men opublicerad.
- `%1` och `%2`-platshållare verifierades mot källtexten.
- `msgfmt --check --check-format`: godkänd, 54 poster.
- `l10n-lint`: {lint.get('errors')} fel och {lint.get('warnings')} varningar.
- `svlang skrivregler`: inga fynd. `svlang svengelska`: inga anglicismer.
- Hunspell flaggade bara produktnamn/egennamn: Bumblebee, PRIME och Deepin.
- swedish-tm gav exakta källmatchningar för 18 av 46 unika texter; swedish-foss-terminology gav exakta poster för 19 av 46. Kontext avgjorde tvetydiga korta UI-verb.

## Kontext

Projektets källkod finns i [linuxdeepin/deepin-graphics-driver-manager](https://github.com/linuxdeepin/deepin-graphics-driver-manager). Bumblebee och PRIME är namn på lösningar för hybridgrafik; se även [Debians NVIDIA Optimus-dokumentation](https://wiki.debian.org/NVIDIA%20Optimus).
'''
(D/'review-summary.md').write_text(report)
print(json.dumps({'rows':len(rows),'old_matches':len(matched),'old_targets_refined':len(changes),'new_rows':len(rows)-len(matched),'lint_errors':lint.get('errors'),'lint_warnings':lint.get('warnings')}))
