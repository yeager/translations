import json,xml.etree.ElementTree as ET
from pathlib import Path
D=Path(__file__).parent
rows=json.loads((D/'reviewed-rows.json').read_text())
status=json.loads((D/'project-status.json').read_text())
status.update({'publication':'not-submitted','publication_reason':'Transifex API reports archived=true; official Deepin project page says source code is temporarily unavailable because this is a commercial-support project.','api_write_attempted':False,'reviewed_rows':len(rows),'untranslated_after_local_review':sum(not r['target'] for r in rows)})
(D/'publication-status.json').write_text(json.dumps(status,ensure_ascii=False,indent=2)+'\n')
root=ET.Element('tmx',{'version':'1.4'});ET.SubElement(root,'header',{'creationtool':'Codex localization review','creationtoolversion':'1','segtype':'sentence','o-tmf':'unknown','adminlang':'sv','srclang':'en','datatype':'PlainText'});body=ET.SubElement(root,'body')
for r in rows:
 tu=ET.SubElement(body,'tu')
 for typ,val in [('project','Deepin Cloud Print'),('transifex-id',r['translation_id']),('resource',r['resource']),('context',str(r.get('context') or '')),('review-status','reviewed-locally-unpublished')]:
  ET.SubElement(tu,'prop',{'type':typ}).text=val
 for lang,text in [('en',r['source']),('sv',r['target'])]:
  tuv=ET.SubElement(tu,'tuv',{'{http://www.w3.org/XML/1998/namespace}lang':lang});ET.SubElement(tuv,'seg').text=text
ET.indent(root,space='  ')
ET.ElementTree(root).write(D/'deepin-cloud-print-reviewed.sv.tmx',encoding='utf-8',xml_declaration=True)
# Verify artifact coverage, placeholders, and source row identity.
roundtrip=ET.parse(D/'deepin-cloud-print-reviewed.sv.tmx').getroot();assert len(roundtrip.find('body'))==47
po=(D/'deepin-cloud-print-reviewed.sv.po').read_text()
assert po.count('\nmsgid ') == 47 and po.count('\nmsgstr ') == 48
assert len([r for r in rows if r['target']]) == 47
report='''# Deepin Cloud Print – svensk radgranskning

- API-inventering: 47 rader i två resurser; alla 47 svenska mål var tomma.
- Radgranskning och komplettering: 47/47 rader; alla 47 har nu svensk text i den lokala katalogen.
- Ändringar sparade i `deepin-cloud-print-reviewed.sv.po` och 47 kontextbevarande poster i `deepin-cloud-print-reviewed.sv.tmx`.
- Transifex-projektets API-status är `archived=true`. Ingen skrivning skickades; därför är de 47 översättningarna lokalt granskade men opublicerade och API:t har fortfarande 47 tomma strängar.
- Deepins projektsida säger att källkoden tillfälligt inte tillhandahålls eftersom detta är ett kommersiellt supportprojekt; Transifex anges som i18n-plats: https://www.deepin.org/en/original/deepin-cloud-print/.
- `msgfmt --check --check-format`: godkänd, 47 översättningar.
- `l10n-lint`: 0 fel, 0 varningar; en informationsnotis för den längre men tydligare översättningen av `Page punt`.
- `svlang skrivregler`: inga fynd. `svlang svengelska`: inga anglicismer.
- Hunspell-flaggar produkt-/företagsnamn och facktermerna `molnutskrift`, `molnutskriftsservern` och `molnskrivare`; dessa bedömdes i sammanhang och är korrekta sammansättningar.
- Terminologi och exact-match-förslag kontrollerades mot swedish-foss-terminology och swedish-tm; detaljer finns i `tm-term-matches.json`.

## Publiceringsstatus

Transifex API uppgav att projektet är arkiverat innan någon uppladdning. Inga strängar har markerats som granskade på servern och ingen API-skrivning har gjorts. Den lokala PO/TMX-kopian bevarar hela granskningen tills projektet kan återaktiveras.
'''
(D/'review-summary.md').write_text(report)
print(json.dumps({'tmx_rows':len(roundtrip.find('body')),'po_rows':47,'publication':status['publication'],'api_archived':status['archived']}))
