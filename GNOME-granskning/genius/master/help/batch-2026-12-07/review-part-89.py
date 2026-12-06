import json, re
from pathlib import Path
import polib
base=Path(__file__).parent
g=base.parent
po_path=g/'genius.master.help.sv.reviewed.po'
baseline=base/'review-baseline-part-89.po'
active=[e for e in polib.pofile(str(baseline)) if not e.obsolete]
assert len(active)==2466
proposals={
2201:'Returnerar en vektor där varje element i X förekommer endast en gång.',
2204:'Returnerar mängddifferensen X-Y (X och Y är vektorer som används som mängder).',
2207:'Returnerar unionen av X och Y (X och Y är vektorer som används som mängder).',
2211:'Beräknar Macaulay-gränsen vid grad d+1 för en Hilbertfunktion som har värdet c vid grad d (operatorn c^&lt;d&gt; från Greens bevis).',
2214:'Operatorn c_&lt;d&gt; i Greens bevis för Macaulays sats.',
2217:'Returnera Macaulayrepresentationen av ordning d för det positiva heltalet c.',
2220:'ASCIIToString (vektor)',
2221:'Omvandla en vektor med ASCII-värden till en sträng. Se även <link linkend="gel-function-StringToASCII"><function>StringToASCII</function></link>.',
2225:'AlphabetToString (vektor,alfabet)',
}
notes={
2201:'Rättade betydelsefelet: funktionen returnerar en vektor, inte en mängd.',
2204:'Ersatte felaktigt och oidiomatiskt "föreställer att vara mängder" med etablerat språk för mängddifferensen.',
2207:'Förenklade den onödigt tunga frasen "mängdteoretiska unionen" och rättade beskrivningen av vektorerna.',
2211:'Gjorde fragmentet till en fullständig funktionsbeskrivning och klargjorde att gränsen gäller värdet vid grad d+1.',
2214:'Gjorde fragmentet idiomatiskt och bevarade den matematiska operatorn och apostrofgenitiven.',
2217:'Gjorde ordningsangivelsen d naturlig på svenska utan att ändra matematisk innebörd.',
2220:'Lokaliserade det översättningsbara metavariabelnamnet vec till vektor.',
2221:'Bytte den mindre idiomatiska instruktionen "Konvertera" mot "Omvandla".',
2225:'Lokaliserade metavariablerna vec och alphabet till vektor respektive alfabet.',
}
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
 val=proposals[pos].replace('\\','\\\\').replace('"','\\"').replace('\n','\\n')
 blocks[bi]=block[:m.start()]+'msgstr "'+val+'"'+block[m.end():];seen.add(pos)
assert seen==set(proposals),seen
po_path.write_text(''.join(blocks),encoding='utf-8')
new=[e for e in polib.pofile(str(po_path)) if not e.obsolete]
technical={2202,2203,2205,2206,2209,2210,2212,2213,2215,2216,2219,2222,2224}
rows=[]
for i in range(2201,2226):
 o=active[i-1];n=new[i-1]
 rows.append({'po_entry':i,'msgid':o.msgid,'current':o.msgstr,'proposed':n.msgstr,'changed':o.msgstr!=n.msgstr,'nontranslatable_code_example':i in technical,'reviewed':True,'review_note':notes.get(i,'Granskad mot aktuell engelska post och genius.xml från upstream-commit cd4f69c499c3e5714b6d01a23403fbf4df912747. Länkar, markup och GEL-identifierare kontrollerades.')})
for name,data in [('row-review-part-89.json',rows),('reviewed-changes-part-89.json',rows),('review-changes-part-89.json',[r for r in rows if r['changed']])]:
 (base/name).write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'reviewed':len(rows),'semantic':sum(not r['nontranslatable_code_example'] for r in rows),'technical':sum(r['nontranslatable_code_example'] for r in rows),'changed':sum(r['changed'] for r in rows)},ensure_ascii=False))
