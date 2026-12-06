import json, re
from pathlib import Path
import polib
base=Path(__file__).parent
g=base.parent
po_path=g/'genius.master.help.sv.reviewed.po'
baseline=base/'review-baseline-part-74.po'
if not baseline.exists(): baseline.write_bytes(po_path.read_bytes())
active=[e for e in polib.pofile(str(baseline)) if not e.obsolete]
assert len(active)==2466
proposals={
 1826:'Den 1/3-variant som används innebär att om punkterna är x0,x1,x2,…,xn, beräknas integralen enligt ((b-a)/n) * (f(x0) + 4*f(x1) + 2*f(x2) + … + 4*f(x(n-1)) + f(xn)).',
 1830:'CompositeSimpsonsRule (f,len)',
 1831:'Integrera funktionen som representeras av vektorn <varname>f</varname> med Simpsons sammansatta regel. Vektorns värden ska motsvara lika stora delintervall. Integrationsintervallet antas ha längden <varname>len</varname>; om intervallet är [a,b] ska <varname>len</varname> alltså vara b-a. Vektorn <varname>f</varname> ska innehålla minst tre värden (motsvarande två delintervall). Vanligtvis används 1/3-regeln. Om antalet delintervall är udda används 3/8-regeln för de tre sista delintervallen.',
 1833:'CompositeSimpsonsRuleTolerance (f,a,b,FourthDerivativeBound,Tolerance)',
 1834:'Integrera f med Simpsons sammansatta 1/3-regel på intervallet [a,b]. Antalet steg beräknas utifrån en övre gräns för den fjärde derivatan och den önskade toleransen.',
 1837:'Försök först att beräkna derivatan symboliskt och därefter numeriskt.',
 1841:'Returnera en funktion som är den jämna periodiska utvidgningen av <function>f</function> med halvperioden <varname>L</varname>. Funktionen definieras på intervallet <userinput>[0,L]</userinput>, utvidgas så att den är jämn på <userinput>[-L,L]</userinput> och görs sedan periodisk med perioden <userinput>2*L</userinput>.',
 1845:'Returnera en funktion som motsvarar Fourierserien med koefficienterna i vektorerna <varname>a</varname> (sinus) och <varname>b</varname> (cosinus). Observera att <userinput>a@(1)</userinput> är konstantkoefficienten. Det innebär att <userinput>a@(n)</userinput> avser termen <userinput>cos(x*(n-1)*pi/L)</userinput>, medan <userinput>b@(n)</userinput> avser termen <userinput>sin(x*n*pi/L)</userinput>. Vektorn <varname>a</varname> eller <varname>b</varname> kan vara <constant>null</constant>.',
 1849:'Funktionen tillämpar Gauss–Kronrod-regeln G7 K15 en gång på intervallet [a,b]. Den returnerar en vektor där det första elementet är en uppskattning av integralen och det andra en uppskattning av felet, beräknad som absolutbeloppet av skillnaden mellan G7- och K15-approximationerna. Resultatet är redan ganska bra, men ofta är det bättre att anropa funktionen inifrån <link linkend="gel-function-AdaptiveGaussKronrod"><function>AdaptiveGaussKronrod</function></link>, som är standard för <link linkend="gel-function-NumericalIntegral"><function>NumericalIntegral</function></link>.'
}
notes={
 1826:'Gjorde formelbeskrivningen idiomatisk utan att ändra uttrycket eller punktnamnen.',
 1830:'Återställde GEL-argumentet len exakt enligt CompositeSimpsonsRuleData(f, len) i integration.gel; det är ett identifierarnamn, inte svensk löptext.',
 1831:'Gjorde beskrivningen naturlig och återställde det formella argumentet len i varname-markup. Källkodens indataform, delintervall och Simpsons-regler bevarades.',
 1833:'Återställde de formella GEL-argumenten FourthDerivativeBound och Tolerance exakt enligt funktionsdefinitionen i integration.gel.',
 1834:'Förtydligade metoden och uttryckte FourthDerivativeBound som en övre gräns för den fjärde derivatan.',
 1837:'Tog bort upprepningen och gjorde instruktionen direkt.',
 1841:'Förbättrade grammatiken och tydliggjorde de två stegen i den jämna periodiska utvidgningen.',
 1845:'Förbättrade flytet och bevarade alla koefficientnamn, matematiska uttryck och null-värdet; källans etiketter för a/b bevaras trots att formlerna senare förefaller motsäga dem.',
 1849:'Rättade pronomen och tydliggjorde att feluppskattningen är absolutbeloppet av skillnaden, vilket bekräftas av implementationen GaussKronrodRule i integration.gel.'
}
technical={1829,1830,1832,1833,1835,1836,1839,1840,1843,1844,1847,1848,1850}
# Replace one msgstr per PO entry by stable positional identity (context + msgid occurrence).
blocks=re.split(r'(\n\s*\n)',baseline.read_text(encoding='utf-8'))
seen=set(); pos=0
for bi,block in enumerate(blocks):
 if not block.strip(): continue
 try: one=polib.pofile(block)
 except Exception: continue
 if not one: continue
 e=one[0]
 if e.obsolete: continue
 pos+=1
 if pos not in proposals: continue
 m=re.search(r'(?m)^msgstr\s+"(?:[^"\\]|\\.)*"(?:\n"(?:[^"\\]|\\.)*")*',block)
 assert m, pos
 val=proposals[pos].replace('\\','\\\\').replace('"','\\"').replace('\n','\\n')
 blocks[bi]=block[:m.start()]+'msgstr "'+val+'"'+block[m.end():]
 seen.add(pos)
assert seen==set(proposals),(seen,set(proposals))
po_path.write_text(''.join(blocks),encoding='utf-8')
reviewed=[e for e in polib.pofile(str(po_path)) if not e.obsolete]
rows=[]
for i in range(1826,1851):
 old=active[i-1]; new=reviewed[i-1]
 rows.append({'po_entry':i,'msgid':old.msgid,'current':old.msgstr,'proposed':new.msgstr,'changed':old.msgstr!=new.msgstr,'nontranslatable_code_example':i in technical,'reviewed':True,'review_note':notes.get(i,'Källans DocBook-markup, länk, GEL-identifierare, formel eller matematisk konvention kontrollerades och bevarades.')})
for name,data in [('row-review-part-74.json',rows),('reviewed-changes-part-74.json',rows),('review-changes-part-74.json',[r for r in rows if r['changed']])]:
 (base/name).write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'reviewed':len(rows),'semantic':sum(not r['nontranslatable_code_example'] for r in rows),'technical':len(technical),'changed':sum(r['changed'] for r in rows),'remaining':2466-1850},ensure_ascii=False))
