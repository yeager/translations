import json
from pathlib import Path
from xml.etree.ElementTree import Element,SubElement,ElementTree
D=Path(__file__).parent;rows=json.loads((D/'cookbook-source.json').read_text())
tr={
'New category name not found in data':{'other':'Det gick inte att hitta det nya kategorinamnet i data'},
'Recipe not found.':{'other':'Receptet hittades inte.'},
'An unexpected error occurred during import.':{'other':'Ett oväntat fel uppstod vid importen.'},
'Could not guess image URL scheme from recipe URL.':{'other':'Det gick inte att härleda protokollet för bildens URL från receptets URL.'},
'Warning %u occurred while parsing the HTML.:Warning %u occurred %n times while parsing the HTML.':{'one':'Varning %u uppstod vid tolkning av HTML.','other':'Varning %u uppstod %n gånger vid tolkning av HTML.'},
'Error %u occurred while parsing the HTML.:Error %u occurred %n times while parsing the HTML.':{'one':'Fel %u uppstod vid tolkning av HTML.','other':'Fel %u uppstod %n gånger vid tolkning av HTML.'},
'Fatal error %u occurred while parsing the HTML.:Fatal error %u occurred %n times while parsing the HTML.':{'one':'Allvarligt fel %u uppstod vid tolkning av HTML.','other':'Allvarligt fel %u uppstod %n gånger vid tolkning av HTML.'},
'Exception while downloading recipe: %s':{'other':'Ett undantag inträffade när receptet hämtades: %s'},
'Download failed as HTTP status code %d is not in expected range.':{'other':'Nedladdningen misslyckades eftersom HTTP-statuskoden %d ligger utanför det förväntade intervallet.'},
'Could not find a valid encoding for the downloaded page.':{'other':'Det gick inte att hitta en giltig teckenkodning för den hämtade sidan.'},
'Recipe array was null':{'other':'Receptlistan saknade värde (null)'},
'Field "name" is required':{'other':'Fältet "name" är obligatoriskt'},
'Import Error':{'other':'Importfel'},
'Import failed.':{'other':'Importen misslyckades.'},
}
assert len(rows)==len(tr)==14 and {x['source'] for x in rows}==set(tr)
targets=[]
for x in rows:
 forms=tr[x['source']]
 assert x['pluralized']==('one' in forms),(x['source'],x['pluralized'],forms)
 assert set(forms)==set(x['source_forms']),(x['source'],x['source_forms'],forms)
 targets.append({'id':x['id'],'key_id':x['key_id'],'source':x['source'],'pluralized':x['pluralized'],'source_forms':x['source_forms'],'target':forms})
(D/'cookbook-targets.json').write_text(json.dumps(targets,ensure_ascii=False,indent=2)+'\n')
def q(s):return json.dumps(s,ensure_ascii=False)
po=['msgid ""','msgstr ""','"Project-Id-Version: Nextcloud Cookbook\\n"','"Last-Translator: Jonatan Nyberg\\n"','"Language-Team: Swedish\\n"','"MIME-Version: 1.0\\n"','"PO-Revision-Date: 2026-12-12 00:00+0000\\n"','"Language: sv\\n"','"Content-Type: text/plain; charset=UTF-8\\n"','"Content-Transfer-Encoding: 8bit\\n"','"Plural-Forms: nplurals=2; plural=(n != 1);\\n"','']
for x in targets:
 po += [f'msgctxt {q("Transifex ID: "+x["id"])}']
 if x['pluralized']:
  po += [f'msgid {q(x["source_forms"]["one"])}',f'msgid_plural {q(x["source_forms"]["other"])}',f'msgstr[0] {q(x["target"]["one"])}',f'msgstr[1] {q(x["target"]["other"])}','']
 else:po += [f'msgid {q(x["source_forms"]["other"])}',f'msgstr {q(x["target"]["other"])}','']
(D/'cookbook-reviewed-2026-12-12.sv.po').write_text('\n'.join(po))
tmx=Element('tmx',version='1.4');SubElement(tmx,'header',{'creationtool':'translation-review','creationtoolversion':'1','segtype':'sentence','o-tmf':'unknown','adminlang':'en','srclang':'en','datatype':'PlainText'});body=SubElement(tmx,'body')
for x in targets:
 for form in (('one','other') if x['pluralized'] else ('other',)):
  tu=SubElement(body,'tu',{'tuid':x['id']+':'+form});a=SubElement(tu,'tuv',{'{http://www.w3.org/XML/1998/namespace}lang':'en'});SubElement(a,'seg').text=x['source_forms'][form];b=SubElement(tu,'tuv',{'{http://www.w3.org/XML/1998/namespace}lang':'sv'});SubElement(b,'seg').text=x['target'][form]
ElementTree(tmx).write(D/'cookbook-reviewed-2026-12-12.tmx',encoding='utf-8',xml_declaration=True)
(D/'cookbook-targets.txt').write_text('\n'.join(x['id'] for x in targets)+'\n')
print('Prepared',len(targets),'source strings,',sum(2 if x['pluralized'] else 1 for x in targets),'forms')
