import json,re
from pathlib import Path
import polib
base=Path(__file__).parent; g=base.parent; po_path=g/'genius.master.help.sv.reviewed.po'; baseline=base/'review-baseline-part-77.po'
if not baseline.exists():baseline.write_bytes(po_path.read_bytes())
active=[e for e in polib.pofile(str(baseline)) if not e.obsolete];assert len(active)==2466
proposals={
 1904:'Returnera en funktion som motsvarar sinus-Fourierserien för <function>f</function>, med halvperioden <varname>L</varname>. Vi utgår från <function>f</function> definierad på <userinput>[0,L]</userinput>; dess udda periodiska utvidgning används för att beräkna Fourierserien, som bara innehåller sinustermer. Beräkningen går upp till den <varname>N</varname>:e harmoniska termen. Koefficienterna beräknas med numerisk integration via <link linkend="gel-function-NumericalIntegral"><function>NumericalIntegral</function></link>.',
 1907:'Integrera f från a till b med den regel som anges av NumericalIntegralFunction. Som standard är NumericalIntegralFunction inställd på <link linkend="gel-function-AdaptiveGaussKronrod"><function>AdaptiveGaussKronrod</function></link>, som använder en adaptiv algoritm baserad på Gauss-Kronrod-regeln G7 K15. Algoritmen kan returnera <constant>null</constant> om den inte hittar en approximation inom toleransen inom ett inställbart maximalt antal iterationer.',
 1908:'Gauss-Kronrod har varit standardalgoritmen från och med version 1.0.28.',
 1911:'Försök beräkna vänsterderivatan numeriskt.',
 1913:'NumericalLimitAtInfinity (_f,step_fun,tolerance,successive_for_success,N)',
 1914:'Försök beräkna gränsvärdet för f(step_fun(i)) när i ökar från 1 till N.',
 1917:'Försök beräkna högerderivatan numeriskt.',
 1920:'Returnera en funktion som är den udda periodiska utvidgningen av <function>f</function>, med halvperioden <varname>L</varname>. Funktionen definieras på intervallet <userinput>[0,L]</userinput>, utvidgas till en udda funktion på <userinput>[-L,L]</userinput> och görs sedan periodisk med perioden <userinput>2*L</userinput>.',
 1924:'Beräkna den ensidiga derivatan med fempunktsformeln.'
}
notes={
 1904:'Rättade satsfogningarna och beskrev den udda periodiska utvidgningen direkt. Använde ”N:e harmoniska termen” för att inte blanda ihop harmonisk ordning med övertoner. Bevarade alla DocBook-taggar och uttryck.',
 1907:'Gjorde integrationsbeskrivningen idiomatisk och redde ut standardsättningen och när null kan returneras. Bevarade funktions-, metod- och regelidentifierare samt DocBook-markup.',
 1908:'Ersatte den redundanta tidsfrasen ”sedan ... och framåt” med idiomatisk svenska ”från och med”.',
 1911:'Gjorde beskrivningen av numerisk vänsterderivata idiomatisk.',
 1913:'Återställde GEL-signaturens argumentnamn exakt efter kontroll mot aktuell implementation i lib/calculus/limits.gel; det är körbar funktionssyntax, inte utbytbara svenska metavariabler.',
 1914:'Bytte den oidiomatiska formuleringen ”medan i går” mot ”när i ökar” och bevarade uttrycket f(step_fun(i)) och gränserna.',
 1917:'Gjorde beskrivningen av numerisk högerderivata idiomatisk.',
 1920:'Rättade satsfogningarna och beskrev stegvis hur den udda periodiska utvidgningen bildas. Bevarade intervall- och perioduttrycken.',
 1924:'La till bestämd form i beskrivningen av den ensidiga derivatan och fempunktsformeln.'
}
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
 val=proposals[pos].replace('\\','\\\\').replace('"','\\"').replace('\n','\\n')
 blocks[bi]=block[:m.start()]+'msgstr "'+val+'"'+block[m.end():];seen.add(pos)
assert seen==set(proposals),(seen,set(proposals));po_path.write_text(''.join(blocks),encoding='utf-8')
reviewed=[e for e in polib.pofile(str(po_path)) if not e.obsolete]
technical={1902,1903,1905,1906,1909,1910,1912,1913,1915,1916,1918,1919,1922,1923,1925}
rows=[]
for i in range(1901,1926):
 o=active[i-1];n=reviewed[i-1]
 rows.append({'po_entry':i,'msgid':o.msgid,'current':o.msgstr,'proposed':n.msgstr,'changed':o.msgstr!=n.msgstr,'nontranslatable_code_example':i in technical,'reviewed':True,'review_note':notes.get(i,'Granskad mot aktuell engelska källtext i C/genius.xml. DocBook-markup, länk, GEL-identifierare och teknisk form kontrollerades och bevarades.')})
for name,data in [('row-review-part-77.json',rows),('reviewed-changes-part-77.json',rows),('review-changes-part-77.json',[r for r in rows if r['changed']])]:
 (base/name).write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'reviewed':len(rows),'semantic':sum(not r['nontranslatable_code_example'] for r in rows),'technical':sum(r['nontranslatable_code_example'] for r in rows),'changed':sum(r['changed'] for r in rows)},ensure_ascii=False))
