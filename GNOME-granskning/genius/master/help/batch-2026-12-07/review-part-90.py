import json,re
from pathlib import Path
import polib
base=Path(__file__).parent;g=base.parent;po_path=g/'genius.master.help.sv.reviewed.po';baseline=base/'review-baseline-part-90.po';active=[e for e in polib.pofile(str(baseline)) if not e.obsolete];assert len(active)==2466
proposals={
2226:'Omvandla en vektor med 0-baserade alfabetvärden (positioner i alfabetssträngen) till en sträng. En <constant>null</constant>-vektor ger en tom sträng. Se även <link linkend="gel-function-StringToAlphabet"><function>StringToAlphabet</function></link>.',
2230:'StringToASCII (sträng)',
2231:'Omvandla en sträng till en radvektor med ASCII-värden. Se även <link linkend="gel-function-ASCIIToString"><function>ASCIIToString</function></link>.',
2234:'StringToAlphabet (sträng,alfabet)',
2235:'Omvandla en sträng till en (rad)vektor med 0-baserade alfabetvärden (positioner i alfabetssträngen) och värdet -1 för okända bokstäver. En tom sträng ger <constant>null</constant>. Se även <link linkend="gel-function-AlphabetToString"><function>AlphabetToString</function></link>.',
2240:'Försöker symboliskt derivera funktionen f, där f är en funktion av en variabel.',
2244:'Försöker symboliskt derivera funktionen f, där f är en funktion av en variabel. Returnerar <constant>null</constant> vid misslyckande utan att visa något meddelande. (Se <link linkend="gel-function-SymbolicDerivative"><function>SymbolicDerivative</function></link>)',
2247:'Försöker symboliskt derivera en funktion n gånger. (Se <link linkend="gel-function-SymbolicDerivative"><function>SymbolicDerivative</function></link>)',
2250:'Försöker symboliskt derivera en funktion n gånger utan att visa något meddelande. Returnerar <constant>null</constant> om försöket misslyckas. (Se <link linkend="gel-function-SymbolicNthDerivative"><function>SymbolicNthDerivative</function></link>)',
}
notes={2226:'Rättade alfabetsvärdenas nollbaserade indexering och gjorde null-vektorens resultat idiomatiskt.',2230:'Lokaliserade det översättningsbara metavariabelnamnet str till sträng.',2231:'Använde den idiomatiska instruktionen Omvandla och den naturliga termen radvektor.',2234:'Lokaliserade metavariabeln str till sträng; alfabet var redan korrekt lokaliserat.',2235:'Gjorde indexeringen tydligt nollbaserad, beskrev värdet -1 och använde det naturliga verbet ger.',2240:'Ersatte det mindre idiomatiska differentiera med svensk matematikterm derivera och skrev beskrivningen som funktionsbeteende.',2244:'Rättade den ogrammatiska satsfogningen och förklarade att funktionen misslyckas tyst utan meddelande.',2247:'Använde konsekvent derivera och funktionsbeskrivningens presensform.',2250:'Ersatte tyst med den tydliga innebörden utan att visa något meddelande och rättade grammatiken.'}
blocks=re.split(r'(\n\s*\n)',baseline.read_text(encoding='utf-8'));seen=set();pos=0
for bi,block in enumerate(blocks):
 if not block.strip():continue
 try: one=polib.pofile(block)
 except Exception:continue
 if not one:continue
 e=one[0]
 if e.obsolete:continue
 pos+=1
 if pos not in proposals:continue
 m=re.search(r'(?m)^msgstr\s+"(?:[^"\\]|\\.)*"(?:\n"(?:[^"\\]|\\.)*")*',block);assert m,pos
 val=proposals[pos].replace('\\','\\\\').replace('"','\\"').replace('\n','\\n');blocks[bi]=block[:m.start()]+'msgstr "'+val+'"'+block[m.end():];seen.add(pos)
assert seen==set(proposals),seen
po_path.write_text(''.join(blocks),encoding='utf-8');new=[e for e in polib.pofile(str(po_path)) if not e.obsolete];technical={2227,2229,2232,2233,2236,2238,2239,2241,2242,2243,2245,2246,2248,2249};rows=[]
for i in range(2226,2251):
 o=active[i-1];n=new[i-1];rows.append({'po_entry':i,'msgid':o.msgid,'current':o.msgstr,'proposed':n.msgstr,'changed':o.msgstr!=n.msgstr,'nontranslatable_code_example':i in technical,'reviewed':True,'review_note':notes.get(i,'Granskad mot aktuell engelska post och genius.xml från upstream-commit cd4f69c499c3e5714b6d01a23403fbf4df912747. Länkar, markup och GEL-identifierare kontrollerades.')})
for name,data in [('row-review-part-90.json',rows),('reviewed-changes-part-90.json',rows),('review-changes-part-90.json',[r for r in rows if r['changed']])]: (base/name).write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'reviewed':len(rows),'semantic':sum(not r['nontranslatable_code_example'] for r in rows),'technical':sum(r['nontranslatable_code_example'] for r in rows),'changed':sum(r['changed'] for r in rows)},ensure_ascii=False))
