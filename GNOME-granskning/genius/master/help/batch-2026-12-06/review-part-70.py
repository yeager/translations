import json,re,polib
from pathlib import Path
base=Path(__file__).parent;g=base.parent;po=g/'genius.master.help.sv.reviewed.po';baseline=base/'review-baseline-part-70.po'
if not baseline.exists(): baseline.write_text(po.read_text(encoding='utf-8'),encoding='utf-8')
parsed=polib.pofile(str(po));active=[e for e in parsed if not e.obsolete];assert len(active)==2466
base_active=[e for e in polib.pofile(str(baseline)) if not e.obsolete];assert len(base_active)==2466
proposals={
 1738:'Beräkna Fibonaccitalet med index <varname>n</varname>, det vill säga talet som definieras rekursivt av <userinput>Fibonacci(n) = Fibonacci(n-1) + Fibonacci(n-2)</userinput> och <userinput>Fibonacci(1) = Fibonacci(2) = 1</userinput>.',
 1739:'Se <ulink url="https://en.wikipedia.org/wiki/Fibonacci_number">Wikipedia</ulink>, <ulink url="http://planetmath.org/FibonacciSequence">Planetmath</ulink> eller <ulink url="http://mathworld.wolfram.com/FibonacciNumber.html">Mathworld</ulink> för mer information.',
 1741:'FrobeniusNumber (v,argument...)',
 1742:'Beräkna Frobenius-talet, det vill säga det största tal som inte kan skrivas som en icke-negativ heltalskombination av elementen i en given vektor med icke-negativa heltalselement. Vektorn kan anges som separata tal eller som en enda vektor. Största gemensamma delaren för alla talen ska vara 1.',
 1743:'Se <ulink url="https://en.wikipedia.org/wiki/Coin_problem">Wikipedia</ulink> eller <ulink url="http://mathworld.wolfram.com/FrobeniusNumber.html">Mathworld</ulink> för mer information.',
 1745:'GaloisMatrix (kombinationsregel)',
 1746:'Galois-matris för en linjär kombinationsregel (a_1*x_1+...+a_n*x_n=x_(n+1)).',
 1749:'Hitta vektorn <varname>c</varname> med icke-negativa heltal så att skalärprodukten av den och <varname>v</varname> är lika med n. Om det inte är möjligt returneras <constant>null</constant>. <varname>v</varname> bör anges sorterad i stigande ordning och bestå av icke-negativa heltal.'
}
def quote(s): return '"'+s.replace('\\','\\\\').replace('"','\\"').replace('\n','\\n')+'"'
blocks=re.split(r'(\n\s*\n)',baseline.read_text(encoding='utf-8'));seen=set()
for bi,block in enumerate(blocks):
 if not block.strip():continue
 try: pp=polib.pofile(block)
 except Exception:continue
 if not pp:continue
 e=pp[0];idx=next((i+1 for i,x in enumerate(active) if x.msgid==e.msgid and x.msgctxt==e.msgctxt),None)
 if idx not in proposals:continue
 m=re.search(r'(?m)^msgstr\s+"(?:[^"\\]|\\.)*"(?:\n"(?:[^"\\]|\\.)*")*',block);assert m,idx
 blocks[bi]=block[:m.start()]+'msgstr '+quote(proposals[idx])+block[m.end():];seen.add(idx)
assert seen==set(proposals),(seen,set(proposals));po.write_text(''.join(blocks),encoding='utf-8')
new=polib.pofile(str(po));assert len([e for e in new if not e.obsolete])==2466
technical={1727,1728,1731,1732,1735,1736,1740,1744,1747,1748}
notes={
1738:'Ersatte ”numret” med det matematiska ”talet” och skrev om ordningen idiomatiskt; <varname>n</varname> bevarades som index.',
1739:'Gjorde uppräkningen av tre källor idiomatisk på svenska och bevarade samtliga URL:er och länketiketter.',
1741:'Översatte den beskrivande metavariabeln arg till argument enligt GNOME:s regel för lokaliserbara argumentnamn; v och funktionsnamnet är oförändrade.',
1742:'Skrev om den otydliga heltalskombinationsbeskrivningen så att icke-negativa heltalskoefficienter och vektorelement framgår; utvecklade GCD-begreppet till största gemensamma delaren.',
1743:'Kontrollerade båda källänkarna och behöll deras etiketter och URL:er.',
1745:'Rättade ett lokaliserat argumentnamn till konsekvent ”kombinationsregel” i funktionssignaturen.',
1746:'Rättade ”givet” till ”för en ... regel” och använde ”kombinationsregel”; uttrycket bevarades exakt.',
1749:'Rättade ofullständig bisats och otydligt pronomen i beskrivningen av skalärprodukten; variablerna, null-markupen och villkoren bevarades.'}
rows=[]
for i in range(1726,1751):
 e=active[i-1];old=base_active[i-1];o=old.msgstr;v=proposals.get(i,o)
 rows.append({'po_entry':i,'msgid':e.msgid,'current':o,'proposed':v,'changed':o!=v,'nontranslatable_code_example':i in technical,'reviewed':True,'review_note':notes.get(i,'Länktext, alias, GEL-funktionsnamn, argument eller matematisk symbol kontrollerades mot aktuell källtext och bevarades.')})
for name,data in [('row-review-part-70.json',rows),('reviewed-changes-part-70.json',rows),('review-changes-part-70.json',[r for r in rows if r['changed']])]:
 (base/name).write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'entries':len(rows),'changed':sum(r['changed'] for r in rows),'visible':sum(not r['nontranslatable_code_example'] for r in rows),'technical':len(technical)}))
