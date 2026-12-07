from pathlib import Path
import json,re,polib
base=Path(__file__).parent;g=base.parent;po=g/'genius.master.help.sv.reviewed.po';baseline=base/'review-baseline-part-96.po';baseline.write_bytes(po.read_bytes())
active=[e for e in polib.pofile(str(baseline)) if not e.obsolete];assert len(active)==2466
proposals={
2377:'Tillgänglig från och med version 1.0.19.',
2381:'Rita en punkt vid <varname>x</varname>,<varname>y</varname>,<varname>z</varname>. Indata kan vara en <varname>n</varname>×3-matris med <varname>n</varname> olika punkter. Funktionen tar i stort sett samma argument som <link linkend="gel-function-SurfacePlotDrawLine">SurfacePlotDrawLine</link>.',
2385:'Ta bort lösningarna som ritats med funktionen <link linkend="gel-function-VectorfieldDrawSolution"><function>VectorfieldDrawSolution</function></link>.',
2386:'Från och med version 1.0.6.',
2388:'VectorfieldDrawSolution (x, y, tsteg, tintervallängd)',
2389:'När ett vektorfältsdiagram visas kan du rita en lösning med angivna startvillkor. Beräkningen använder Runge–Kutta-standardmetoden med steglängden <varname>tsteg</varname> över ett tidsintervall med längden <varname>tintervallängd</varname>. Lösningarna ligger kvar i diagrammet tills ett annat diagram visas eller du anropar <link linkend="gel-function-VectorfieldClearSolutions"><function>VectorfieldClearSolutions</function></link>. Du kan också rita lösningar och ange startvillkor med musen i det grafiska gränssnittet.',
2391:'VectorfieldPlot (xfunktion, yfunktion)',
2392:'VectorfieldPlot (xfunktion, yfunktion, x1, x2, y1, y2)',
2393:'Rita ett tvådimensionellt vektorfält. <varname>xfunktion</varname> ska beräkna vektorfältets dx/dt och <varname>yfunktion</varname> dess dy/dt. Funktionerna ska ta två reella tal, <varname>x</varname> och <varname>y</varname>, eller ett komplext tal. Om parametern <link linkend="gel-function-VectorfieldNormalized"><function>VectorfieldNormalized</function></link> är <constant>true</constant> normaliseras vektorernas längd, så att bara riktningen visas.',
2394:'Du kan också ange gränserna för graffönstret med <varname>x1</varname>, <varname>x2</varname>, <varname>y1</varname> och <varname>y2</varname>. Om du inte anger gränser används de som är inställda för tillfället (se <link linkend="gel-function-LinePlotWindow"><function>LinePlotWindow</function></link>).',
2398:'Här är en funktion som beräknar fakulteter: <_:programlisting-1/>',
2400:'Med indrag blir det så här: <_:programlisting-1/>'
}
notes={2377:'Rättade versionsfrasen och anpassade genus till den tillgängliga funktionen.',2381:'Bytte den mindre idiomatiska indata mot argument och stramade upp meningen.',2385:'Ersatte rensar bort med den naturliga uppmaningen ta bort.',2386:'Rättade versionsfrasen.',2388:'Lokaliserade metavariablerna dt och tlen som tsteg och tintervallängd.',2389:'Rättade skrivfelet verktorfält, lokaliserade dt/tlen och förbättrade meningsbyggnaden.',2391:'Lokaliserade metavariablerna funcx/funcy konsekvent som xfunktion/yfunktion.',2392:'Lokaliserade metavariablerna och bevarade gränsvariablerna.',2393:'Lokaliserade funcx/funcy, bytte magnitud mot vektorlängd och förenklade den sista förklaringen.',2394:'Rättade ordföljd och versalisering efter parentes.',2398:'Rättade pluralformen för factorials.',2400:'Ersatte indentering med det svenska ordet indrag.'}
technical={2376,2378,2379,2380,2382,2383,2384,2387,2390,2395,2397,2399}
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
for i in range(2376,2401):
 o=active[i-1];n=new[i-1]
 rows.append({'po_entry':i,'msgid':o.msgid,'current':o.msgstr,'proposed':n.msgstr,'changed':o.msgstr!=n.msgstr,'nontranslatable_code_example':i in technical,'reviewed':True,'review_note':notes.get(i,'Granskad mot aktuell engelska post och genius.xml från upstream-commit cd4f69c499c3e5714b6d01a23403fbf4df912747; GEL-funktionsnamn, kodsyntax och tekniska värden kontrollerade.')})
for name,data in [('row-review-part-96.json',rows),('reviewed-changes-part-96.json',rows),('review-changes-part-96.json',[r for r in rows if r['changed']])]: (base/name).write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'reviewed':len(rows),'semantic':sum(not r['nontranslatable_code_example'] for r in rows),'technical':sum(r['nontranslatable_code_example'] for r in rows),'changed':sum(r['changed'] for r in rows)},ensure_ascii=False))
