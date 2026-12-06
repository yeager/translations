import json,re,polib
from pathlib import Path
base=Path(__file__).parent; g=base.parent; po=g/'genius.master.help.sv.reviewed.po'; baseline=base/'review-baseline-part-73.po'
if not baseline.exists(): baseline.write_bytes(po.read_bytes())
parsed=polib.pofile(str(po)); active=[e for e in parsed if not e.obsolete]
base_active=[e for e in polib.pofile(str(baseline)) if not e.obsolete]
assert len(active)==len(base_active)==2466
proposals={
 1802:'Triangular (nth)',
 1808:'Beräkna antalet kombinationer, det vill säga binomialkoefficienten. <varname>n</varname> kan vara vilket reellt tal som helst.',
 1812:'Beräkna antalet permutationer av <varname>r</varname> tal valda bland talen från 1 till <varname>n</varname>.',
 1813:'Matematisk analys',
 1816:'Beräkna integralen av <function>f</function> över intervallet [a,b] med den adaptiva Gauss–Kronrod-regeln G7 K15. Algoritmen delar intervallet adaptivt tills det relativa felet understiger <link linkend="gel-function-AdaptiveGaussKronrodRelativeTolerance"><function>AdaptiveGaussKronrodRelativeTolerance</function></link> eller det absoluta felet är mindre än <link linkend="gel-function-AdaptiveGaussKronrodAbsoluteTolerance"><function>AdaptiveGaussKronrodAbsoluteTolerance</function></link>. Därefter delas delintervallet med störst fel i två. Detta upprepas tills felet är tillräckligt litet eller <link linkend="gel-function-AdaptiveGaussKronrodMaxIterations"><function>AdaptiveGaussKronrodMaxIterations</function></link> iterationer har uppnåtts.',
 1817:'Om feluppskattningen inte når den angivna toleransen före iterationsgränsen returneras <constant>null</constant> och ett fel skrivs ut.',
 1821:'Beräkna integralen av <function>f</function> över intervallet [a,b] med den adaptiva Gauss–Kronrod-regeln G7 K15. Algoritmen delar intervallet adaptivt tills det relativa felet understiger <varname>reltol</varname> eller det absoluta felet är mindre än <varname>abstol</varname>. Därefter delas delintervallet med störst fel i två. Detta upprepas tills felet är tillräckligt litet eller <link linkend="gel-function-AdaptiveGaussKronrodMaxIterations"><function>AdaptiveGaussKronrodMaxIterations</function></link> iterationer har uppnåtts.',
 1822:'Använd den här funktionen när du behöver en annan precision än standardprecisionen och inte vill ändra globala parametrar, till exempel när lägre precision räcker och beräkningshastigheten är viktig. Använd annars <link linkend="gel-function-AdaptiveGaussKronrod"><function>AdaptiveGaussKronrod</function></link> eller <link linkend="gel-function-NumericalIntegral"><function>NumericalIntegral</function></link>',
 1825:"Integrera <varname>f</varname> på intervallet [a,b] med Simpsons sammansatta 1/3-regel och <varname>n</varname> delintervall. Felgränsen är max(f'''')*h^4*(b-a)/180. <varname>n</varname> ska vara jämnt. Om det angivna <varname>n</varname> är udda ökas det med 1."
}
notes={
 1802:'Rättade signaturen mot implementationen factorial.gel: funktionsargumentet heter nth, inte n.',
 1808:'Förtydligade att det är antalet kombinationer som beräknas och ersatte det stela ”godtyckligt reellt tal” med idiomatisk svenska.',
 1812:'Förtydligade permutationernas urval: r tal väljs bland talen 1 till n.',
 1813:'Använde GNOME:s befintliga Genius-term ”Matematisk analys” i stället för den tvetydiga ”Kalkyl”.',
 1816:'Rättade grammatiken och strukturerade den adaptiva metoden i tydliga steg. Funktionslänkar och kriterierna för relativt respektive absolut fel bevarades.',
 1817:'Gjorde felvillkoret begripligt på svenska och bevarade resultatet null och felutskriften.',
 1821:'Rättade dokumentationens omkastade toleransargument efter kontroll av integration.gel: reltol används för relativ tolerans och abstol för absolut tolerans. Källtexten har alltså en saklig omkastning; detta bör rättas uppströms.',
 1822:'Gjorde instruktionen direkt och idiomatisk; båda funktionslänkarna och jämförelsen med standardprecisionen bevarades.',
 1825:'Rättade den fragmentariska formuleringen, behöll formeln exakt inklusive fyra apostrofer och förklarade att ett udda n ökas med 1.'
}
# Replace only each target block's msgstr in the saved baseline, so reruns are deterministic.
blocks=re.split(r'(\n\s*\n)',baseline.read_text(encoding='utf-8')); seen=set()
def quote(s): return '"'+s.replace('\\','\\\\').replace('"','\\"').replace('\n','\\n')+'"'
for bi,block in enumerate(blocks):
 if not block.strip(): continue
 try: one=polib.pofile(block)
 except Exception: continue
 if not one: continue
 e=one[0]; idx=next((i+1 for i,x in enumerate(base_active) if x.msgid==e.msgid and x.msgctxt==e.msgctxt),None)
 if idx not in proposals: continue
 m=re.search(r'(?m)^msgstr\s+"(?:[^"\\]|\\.)*"(?:\n"(?:[^"\\]|\\.)*")*',block); assert m,idx
 blocks[bi]=block[:m.start()]+'msgstr '+quote(proposals[idx])+block[m.end():];seen.add(idx)
assert seen==set(proposals),(seen,set(proposals));po.write_text(''.join(blocks),encoding='utf-8')
technical={1801,1802,1805,1806,1810,1811,1814,1815,1819,1820,1823,1824}
rows=[]
for i in range(1801,1826):
 e=active[i-1]; old=base_active[i-1]; v=proposals.get(i,old.msgstr)
 rows.append({'po_entry':i,'msgid':e.msgid,'current':old.msgstr,'proposed':v,'changed':old.msgstr!=v,'nontranslatable_code_example':i in technical,'reviewed':True,'review_note':notes.get(i,'GEL-funktionsnamn, argument, länk eller matematisk symbol kontrollerades mot aktuell källtext och bevarades.')})
for name,data in [('row-review-part-73.json',rows),('reviewed-changes-part-73.json',rows),('review-changes-part-73.json',[r for r in rows if r['changed']])]: (base/name).write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'entries':len(rows),'changed':sum(r['changed'] for r in rows),'semantic':sum(not r['nontranslatable_code_example'] for r in rows),'technical':len(technical)},ensure_ascii=False))
