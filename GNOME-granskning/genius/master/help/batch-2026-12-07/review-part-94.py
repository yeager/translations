from pathlib import Path
import json,re,polib
base=Path(__file__).parent;g=base.parent;po=g/'genius.master.help.sv.reviewed.po';baseline=base/'review-baseline-part-94.po'
baseline.write_bytes(po.read_bytes());active=[e for e in polib.pofile(str(baseline)) if not e.obsolete];assert len(active)==2466
proposals={2328:'Ta bort de lösningar som ritats med funktionen <link linkend="gel-function-SlopefieldDrawSolution"><function>SlopefieldDrawSolution</function></link>.',2331:'När ett riktningsfältsdiagram visas kan du rita en lösning med angivna startvillkor. Beräkningen använder Runge–Kutta-standardmetoden med steglängden <varname>dx</varname>. Lösningarna ligger kvar i diagrammet tills ett annat diagram visas eller du anropar <link linkend="gel-function-SlopefieldClearSolutions"><function>SlopefieldClearSolutions</function></link>. Du kan också rita lösningar och ange startvillkor med musen i det grafiska gränssnittet.',2333:'SlopefieldPlot (funktion)',2334:'SlopefieldPlot (funktion,x1,x2,y1,y2)',2335:'Visa ett riktningsfältsdiagram. Ange funktionen som <varname>funktion</varname>; den ska ta två reella tal, <varname>x</varname> och <varname>y</varname>, eller ett komplext tal. Du kan också ange gränserna för graffönstret som <varname>x1</varname>, <varname>x2</varname>, <varname>y1</varname> och <varname>y2</varname>. Om du inte anger gränser används de som är inställda för tillfället (se <link linkend="gel-function-LinePlotWindow"><function>LinePlotWindow</function></link>).',2338:'SurfacePlot (funktion)',2339:'SurfacePlot (funktion,x1,x2,y1,y2,z1,z2)',2340:'SurfacePlot (funktion,x1,x2,y1,y2)',2341:'SurfacePlot (funktion,[x1,x2,y1,y2,z1,z2])',2342:'SurfacePlot (funktion,[x1,x2,y1,y2])',2343:'Rita en ytgraf för en funktion som tar antingen två argument eller ett komplext tal. Ange först funktionen och sedan, valfritt, gränserna som <varname>x1</varname>, <varname>x2</varname>, <varname>y1</varname>, <varname>y2</varname>, <varname>z1</varname> och <varname>z2</varname>. Om du inte anger gränser används de som är inställda för tillfället (se <link linkend="gel-function-SurfacePlotWindow"><function>SurfacePlotWindow</function></link>). För närvarande kan Genius bara rita en ytgraf åt gången.',2344:'Om z-gränserna inte anges används funktionens maximi- och minimivärden.',2348:'Visa fönstret för ytgrafer och ta bort alla funktioner och andra linjer som redan har ritats.',2349:'Finns från och med version 1.0.19.'}
notes={2328:'Ersatte det oprecisa rensar bort med ta bort och gjorde sambandet tydligt.',2331:'Standardiserade riktningsfältsdiagram och steglängd; förbättrade meningsbyggnaden.',2333:'Lokaliserade metavariabeln func som funktion.',2334:'Lokaliserade metavariabeln func som funktion och bevarade gränsvariablerna.',2335:'Lokaliserade metavariabeln func även i varname-taggen och förtydligade argumentkravet.',2338:'Lokaliserade metavariabeln func som funktion.',2339:'Lokaliserade metavariabeln func och bevarade gränsvariablerna.',2340:'Lokaliserade metavariabeln func och bevarade gränsvariablerna.',2341:'Lokaliserade metavariabeln func och bevarade intervallsyntaxen.',2342:'Lokaliserade metavariabeln func och bevarade intervallsyntaxen.',2343:'Tydliggjorde vad som ritas, rättade ordföljden och tog bort den oidiomatiska ”ensam ytgraf”.',2344:'Rättade maximi- och minimivärdenas formulering.',2348:'Förbättrade uttrycket ”rensa ut” och gjorde grafåtgärden tydligare.',2349:'Ersatte den oidiomatiska versionsfrasen med etablerad svensk form.'}
technical={2326,2327,2329,2330,2332,2336,2337,2345,2346,2347,2350}
blocks=re.split(r'(\n\s*\n)',baseline.read_text(encoding='utf-8'));pos=0;seen=set()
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
assert seen==set(proposals),(seen,set(proposals));po.write_text(''.join(blocks),encoding='utf-8')
new=[e for e in polib.pofile(str(po)) if not e.obsolete];rows=[]
for i in range(2326,2351):
 o=active[i-1];n=new[i-1]
 rows.append({'po_entry':i,'msgid':o.msgid,'current':o.msgstr,'proposed':n.msgstr,'changed':o.msgstr!=n.msgstr,'nontranslatable_code_example':i in technical,'reviewed':True,'review_note':notes.get(i,'Granskad mot aktuell engelska post och genius.xml från upstream-commit cd4f69c499c3e5714b6d01a23403fbf4df912747; GEL-funktionsnamn, kodsyntax och tekniska värden kontrollerade.')})
for name,data in [('row-review-part-94.json',rows),('reviewed-changes-part-94.json',rows),('review-changes-part-94.json',[r for r in rows if r['changed']])]:
 (base/name).write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'reviewed':len(rows),'semantic':sum(not r['nontranslatable_code_example'] for r in rows),'technical':sum(r['nontranslatable_code_example'] for r in rows),'changed':sum(r['changed'] for r in rows)},ensure_ascii=False))
