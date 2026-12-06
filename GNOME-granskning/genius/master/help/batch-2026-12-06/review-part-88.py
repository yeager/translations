import json,re
from pathlib import Path
import polib
base=Path(__file__).parent;g=base.parent;po_path=g/'genius.master.help.sv.reviewed.po';baseline=base/'review-baseline-part-88.po'
if not baseline.exists():baseline.write_bytes(po_path.read_bytes())
active=[e for e in polib.pofile(str(baseline)) if not e.obsolete];assert len(active)==2466
proposals={
2176:'Beräkna derivatan av ett polynom (representerat som en vektor).',
2179:'Skapa en funktion av ett polynom (representerat som en vektor).',
2182:'Skapa en strängrepresentation av ett polynom (representerat som en vektor).',
2185:'Subtrahera två polynom (representerade som vektorer).',
2188:'Ta bort avslutande nollkoefficienter från vektorn som representerar ett polynom.',
2192:'Returnerar snittet mellan mängderna X och Y (X och Y är vektorer som används som mängder).',
2195:'Returnerar <constant>true</constant> om elementet x tillhör mängden X, där X är en vektor som används som mängd.',
2198:'Returnerar <constant>true</constant> om X är en delmängd av Y (X och Y är vektorer som används som mängder).'
}
notes={2176:'Rättade den oidiomatiska instruktionen Ta derivata och förtydligade vektorrepresentationen.',2179:'Lade till den saknade artikeln och förtydligade att polynomet representeras som en vektor.',2182:'Förtydligade att funktionen skapar en strängrepresentation av polynomet.',2185:'Rättade kongruensen i parentesen: polynomen representeras av vektorer.',2188:'Källkoden visar att TrimPoly tar bort avslutande nollelement; översättningen preciserar detta som avslutande nollkoefficienter.',2192:'Ersatte den felaktiga konstruktionen som föreställer att vara mängder med vektorer som används som mängder.',2195:'Tog bort den överflödiga glossan (sant) efter den oförändrade GEL-konstanten och rättade syftningen.',2198:'Rättade beskrivningen av vektorerna som föreställer att vara mängder.'}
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
assert seen==set(proposals),seen
po_path.write_text(''.join(blocks),encoding='utf-8');new=[e for e in polib.pofile(str(po_path)) if not e.obsolete]
technical={2177,2178,2180,2181,2183,2184,2186,2187,2190,2191,2193,2194,2196,2197,2199,2200};rows=[]
for i in range(2176,2201):
 o=active[i-1];n=new[i-1];rows.append({'po_entry':i,'msgid':o.msgid,'current':o.msgstr,'proposed':n.msgstr,'changed':o.msgstr!=n.msgstr,'nontranslatable_code_example':i in technical,'reviewed':True,'review_note':notes.get(i,'Granskad mot aktuell engelska post och genius.xml från upstream-commit cd4f69c499c3e5714b6d01a23403fbf4df912747. Länkar, markup och GEL-identifierare kontrollerades.')})
for name,data in [('row-review-part-88.json',rows),('reviewed-changes-part-88.json',rows),('review-changes-part-88.json',[r for r in rows if r['changed']])]: (base/name).write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'reviewed':len(rows),'semantic':sum(not r['nontranslatable_code_example'] for r in rows),'technical':sum(r['nontranslatable_code_example'] for r in rows),'changed':sum(r['changed'] for r in rows)},ensure_ascii=False))
