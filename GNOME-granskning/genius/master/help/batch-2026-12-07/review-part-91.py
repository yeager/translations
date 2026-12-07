import json,re
from pathlib import Path
import polib
base=Path(__file__).parent;g=base.parent;po_path=g/'genius.master.help.sv.reviewed.po';baseline=base/'review-baseline-part-91.po';active=[e for e in polib.pofile(str(baseline)) if not e.obsolete];assert len(active)==2466
proposals={
2253:'Försök konstruera en Taylorapproximation kring x0 av grad n. (Se <link linkend="gel-function-SymbolicDerivative"><function>SymbolicDerivative</function></link>)',
2257:'Exportera innehållet i graffönstret till en fil. Filtypen anges som en sträng: "png", "eps" eller "ps". Om typen utelämnas används filändelsen; den måste då vara ".png", ".eps" eller ".ps".',
2259:'Vid lyckad export returneras true. Annars skrivs ett felmeddelande ut och ett undantag utlöses.',
2262:'LinePlot (funktion1,funktion2,funktion3,...)',
2263:'LinePlot (funktion1,funktion2,funktion3,x1,x2)',
2264:'LinePlot (funktion1,funktion2,funktion3,x1,x2,y1,y2)',
2265:'LinePlot (funktion1,funktion2,funktion3,[x1,x2])',
2266:'LinePlot (funktion1,funktion2,funktion3,[x1,x2,y1,y2])',
2267:'Ritar upp en eller flera funktioner som linjer. De första (högst 10) argumenten är funktioner. Därefter kan du vid behov ange graffönstrets gränser med <varname>x1</varname>, <varname>x2</varname>, <varname>y1</varname> och <varname>y2</varname>. Om du utelämnar gränserna används de som redan är inställda (se <link linkend="gel-function-LinePlotWindow"><function>LinePlotWindow</function></link>). Om y-gränserna saknas beräknas funktionerna, varefter deras minsta och största värden används.',
2268:'Parametern <link linkend="gel-function-LinePlotDrawLegends"><function>LinePlotDrawLegends</function></link> styr om teckenförklaringen visas.',
2272:'Visa linjegrafen och ta bort alla funktioner och andra linjer som redan har ritats upp.',
2274:'LinePlotCParametric (funktion,...)',
2275:'LinePlotCParametric (funktion,t1,t2,tsteg)',
}
notes={2253:'Ersatte den oidiomatiska sammansättningen Taylorapproximationsfunktionen med den etablerade Taylorapproximationen och naturlig gradangivelse.',2257:'Förenklade teknisk prosa och klargjorde att en utelämnad typ hämtas från filändelsen.',2259:'Rättade betydelsefelet i exception is raised; ett undantag utlöses, inte flaggas.',2262:'Lokaliserade metavariabeln func1–func3 som fullständiga svenska ord.',2263:'Lokaliserade metavariabeln func1–func3; x1 och x2 är matematiska variabler.',2264:'Lokaliserade metavariabeln func1–func3; matematiska gränsvariabler bevarades.',2265:'Lokaliserade metavariabeln func1–func3 och bevarade intervallsyntaxen.',2266:'Lokaliserade metavariabeln func1–func3 och bevarade intervallsyntaxen.',2267:'Rättade satsfogning och syftning, förtydligade gränsargument och använde idiomatisk svensk grafikbeskrivning.',2268:'Bytte den tvetydiga förklaringen mot den etablerade graftermen teckenförklaring.',2272:'Rättade böjningen och gjorde det tydligare att redan ritade linjer tas bort.',2274:'Lokaliserade metavariabeln func till funktion.',2275:'Lokaliserade metavariablerna func och tinc (tsteg, steglängd); t1 och t2 är matematiska parameterbeteckningar.'}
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
po_path.write_text(''.join(blocks),encoding='utf-8');new=[e for e in polib.pofile(str(po_path)) if not e.obsolete];technical={2251,2252,2254,2261,2269,2270,2271};rows=[]
for i in range(2251,2276):
 o=active[i-1];n=new[i-1];rows.append({'po_entry':i,'msgid':o.msgid,'current':o.msgstr,'proposed':n.msgstr,'changed':o.msgstr!=n.msgstr,'nontranslatable_code_example':i in technical,'reviewed':True,'review_note':notes.get(i,'Granskad mot aktuell engelska post och genius.xml från upstream-commit cd4f69c499c3e5714b6d01a23403fbf4df912747. Länkar, markup och GEL-identifierare kontrollerades.')})
for name,data in [('row-review-part-91.json',rows),('reviewed-changes-part-91.json',rows),('review-changes-part-91.json',[r for r in rows if r['changed']])]: (base/name).write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'reviewed':len(rows),'semantic':sum(not r['nontranslatable_code_example'] for r in rows),'technical':sum(r['nontranslatable_code_example'] for r in rows),'changed':sum(r['changed'] for r in rows)},ensure_ascii=False))
