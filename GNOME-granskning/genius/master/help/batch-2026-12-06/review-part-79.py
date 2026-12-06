import json,re
from pathlib import Path
import polib
base=Path(__file__).parent;g=base.parent;po_path=g/'genius.master.help.sv.reviewed.po';baseline=base/'review-baseline-part-79.po'
if not baseline.exists():baseline.write_bytes(po_path.read_bytes())
active=[e for e in polib.pofile(str(baseline)) if not e.obsolete];assert len(active)==2466
proposals={
 1951:'Argumentet (vinkeln) för ett komplext tal ligger i intervallet (-pi,pi].',
 1954:'Besselfunktion av första slaget, ordning 0. Den är endast implementerad för reella tal.',
 1958:'Besselfunktion av första slaget, ordning 1. Den är endast implementerad för reella tal.',
 1961:'Besselfunktion av första slaget, ordning <varname>n</varname>. Den är endast implementerad för reella tal.',
 1964:'Besselfunktion av andra slaget, ordning 0. Den är endast implementerad för reella tal.',
 1967:'Besselfunktion av andra slaget, ordning 1. Den är endast implementerad för reella tal.',
 1970:'Besselfunktion av andra slaget, ordning <varname>n</varname>. Den är endast implementerad för reella tal.'
}
notes={
 1951:'Gjorde meningen fullständig och tydliggjorde att intervallet gäller argumentet, det vill säga vinkeln.',
 1954:'Skilde beskrivningens två påståenden åt och lade till ett tydligt subjekt; ordning 0 och begränsningen till reella tal bevaras.',
 1958:'Skilde beskrivningens två påståenden åt och lade till ett tydligt subjekt; ordning 1 och begränsningen till reella tal bevaras.',
 1961:'Skilde beskrivningens två påståenden åt och lade till ett tydligt subjekt; GEL-variabeln n och begränsningen till reella tal bevaras.',
 1964:'Skilde beskrivningens två påståenden åt och lade till ett tydligt subjekt; ordning 0 och begränsningen till reella tal bevaras.',
 1967:'Skilde beskrivningens två påståenden åt och lade till ett tydligt subjekt; ordning 1 och begränsningen till reella tal bevaras.',
 1970:'Skilde beskrivningens två påståenden åt och lade till ett tydligt subjekt; GEL-variabeln n och begränsningen till reella tal bevaras.'
}
blocks=re.split(r'(\n\s*\n)',baseline.read_text(encoding='utf-8'));seen=set();pos=0
for bi,block in enumerate(blocks):
 if not block.strip():continue
 try:one=polib.pofile(block)
 except Exception:continue
 if not one:continue
 e=one[0]
 if e.obsolete:continue
 pos+=1
 if pos not in proposals:continue
 m=re.search(r'(?m)^msgstr\s+"(?:[^"\\]|\\.)*"(?:\n"(?:[^"\\]|\\.)*")*',block);assert m,pos
 val=proposals[pos].replace('\\','\\\\').replace('"','\\"').replace('\n','\\n');blocks[bi]=block[:m.start()]+'msgstr "'+val+'"'+block[m.end():];seen.add(pos)
assert seen==set(proposals);po_path.write_text(''.join(blocks),encoding='utf-8')
reviewed=[e for e in polib.pofile(str(po_path)) if not e.obsolete];technical={1952,1953,1956,1957,1959,1960,1962,1963,1965,1966,1968,1969,1971,1972,1974,1975};rows=[]
for i in range(1951,1976):
 o=active[i-1];n=reviewed[i-1];rows.append({'po_entry':i,'msgid':o.msgid,'current':o.msgstr,'proposed':n.msgstr,'changed':o.msgstr!=n.msgstr,'nontranslatable_code_example':i in technical,'reviewed':True,'review_note':notes.get(i,'Granskad mot aktuell engelska källtext i C/genius.xml. DocBook-markup, länk, GEL-identifierare och teknisk form kontrollerades och bevarades.')})
for name,data in [('row-review-part-79.json',rows),('reviewed-changes-part-79.json',rows),('review-changes-part-79.json',[r for r in rows if r['changed']])]:
 (base/name).write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'reviewed':len(rows),'semantic':sum(not r['nontranslatable_code_example'] for r in rows),'technical':sum(r['nontranslatable_code_example'] for r in rows),'changed':sum(r['changed'] for r in rows)},ensure_ascii=False))
