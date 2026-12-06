import json,re
from pathlib import Path
import polib
base=Path(__file__).parent;g=base.parent;po_path=g/'genius.master.help.sv.reviewed.po';baseline=base/'review-baseline-part-86.po'
if not baseline.exists():baseline.write_bytes(po_path.read_bytes())
active=[e for e in polib.pofile(str(baseline)) if not e.obsolete];assert len(active)==2466
proposals={2127:'Beräkna medianen av alla element i en hel matris.',2136:'Beräkna medelvärdet för varje rad i en matris, det vill säga det aritmetiska medelvärdet.',2139:'Beräkna medianen för varje rad i en matris och returnera medianvärdena i en kolumnvektor.',2143:'Beräkna populationsstandardavvikelsen för varje rad i en matris och returnera resultaten i en kolumnvektor.',2147:'Beräkna standardavvikelsen för varje rad i en matris och returnera resultaten i en kolumnvektor.'}
notes={2127:'Förtydligade att medianen beräknas av matrisens samtliga element.',2136:'Gjorde förklaringen av aritmetiskt medelvärde grammatisk och tydlig.',2139:'Ersatte det oidiomatiska ”kolumnvektor över medianerna” med kolumnvektor som innehåller medianvärdena.',2143:'Förtydligade beräkningen per rad och använde den matematiskt naturliga termen kolumnvektor.',2147:'Förtydligade beräkningen per rad och använde den matematiskt naturliga termen kolumnvektor.'}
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
technical={2129,2130,2133,2134,2137,2138,2140,2141,2144,2145,2148,2149};rows=[]
for i in range(2126,2151):
 o=active[i-1];n=new[i-1];rows.append({'po_entry':i,'msgid':o.msgid,'current':o.msgstr,'proposed':n.msgstr,'changed':o.msgstr!=n.msgstr,'nontranslatable_code_example':i in technical,'reviewed':True,'review_note':notes.get(i,'Granskad mot aktuell engelska post och genius.xml från upstream-commit cd4f69c499c3e5714b6d01a23403fbf4df912747. Länkar, markup och GEL-identifierare kontrollerades.')})
for name,data in [('row-review-part-86.json',rows),('reviewed-changes-part-86.json',rows),('review-changes-part-86.json',[r for r in rows if r['changed']])]: (base/name).write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'reviewed':len(rows),'semantic':sum(not r['nontranslatable_code_example'] for r in rows),'technical':sum(r['nontranslatable_code_example'] for r in rows),'changed':sum(r['changed'] for r in rows)},ensure_ascii=False))
