import json,re
from pathlib import Path
import polib
base=Path(__file__).parent;g=base.parent;po_path=g/'genius.master.help.sv.reviewed.po';baseline=base/'review-baseline-part-84.po'
if not baseline.exists():baseline.write_bytes(po_path.read_bytes())
active=[e for e in polib.pofile(str(baseline)) if not e.obsolete];assert len(active)==2466
proposals={
2076:'Hitta ett nollställe till en funktion med sekantmetoden. <varname>a</varname> och <varname>b</varname> anger ändpunkterna för det initiala intervallet; <userinput>f(a)</userinput> och <userinput>f(b)</userinput> måste ha olika tecken. <varname>TOL</varname> är den önskade toleransen och <varname>N</varname> anger det högsta antalet iterationer; 0 betyder obegränsat. Funktionen returnerar en vektor <userinput>[lyckad,värde,iteration]</userinput>, där <varname>lyckad</varname> är ett booleskt värde som anger om beräkningen lyckades, <varname>värde</varname> är det senast beräknade värdet och <varname>iteration</varname> anger antalet utförda iterationer.',
2079:'Hitta nollställen med Halleys metod. <varname>f</varname> är funktionen, <varname>df</varname> är derivatan av <varname>f</varname> och <varname>ddf</varname> är andraderivatan av <varname>f</varname>. <varname>gissning</varname> är startvärdet. Funktionen returnerar när två på varandra följande värden skiljer sig åt med mindre än <varname>epsilon</varname>, eller efter <varname>maxn</varname> försök. Om försöksgränsen nås returneras <constant>null</constant> för att ange misslyckande.',
2082:'Exempel på hur du beräknar kvadratroten ur 10: <_:screen-1/>',
2086:'Hitta nollställen med Newtons metod. <varname>f</varname> är funktionen och <varname>df</varname> är derivatan av <varname>f</varname>. <varname>gissning</varname> är startvärdet. Funktionen returnerar när två på varandra följande värden skiljer sig åt med mindre än <varname>epsilon</varname>, eller efter <varname>maxn</varname> försök. Om försöksgränsen nås returneras <constant>null</constant> för att ange misslyckande.',
2092:'Beräkna rötterna till ett polynom av grad 1 till 4 med en av lösningsformlerna för dessa grader. Polynomet ska anges som en vektor med koefficienter. Det innebär att <userinput>4*x^3 + 2*x + 1</userinput> motsvarar koefficientvektorn <userinput>[1,2,0,4]</userinput>. Funktionen returnerar en kolumnvektor med lösningarna.',
2093:'Funktionen anropar <link linkend="gel-function-QuadraticFormula">QuadraticFormula</link>, <link linkend="gel-function-CubicFormula">CubicFormula</link> och <link linkend="gel-function-QuarticFormula">QuarticFormula</link>.',
2096:'Beräkna rötterna till ett andragradspolynom med andragradsekvationens lösningsformel. Polynomet ska anges som en vektor med koefficienter. Det innebär att <userinput>3*x^2 + 2*x + 1</userinput> motsvarar koefficientvektorn <userinput>[1,2,3]</userinput>. Funktionen returnerar en kolumnvektor med de två lösningarna.',
2100:'Beräkna rötterna till ett fjärdegradspolynom med fjärdegradsekvationens lösningsformel. Polynomet ska anges som en vektor med koefficienter. Det innebär att <userinput>5*x^4 + 2*x + 1</userinput> motsvarar koefficientvektorn <userinput>[1,2,0,0,5]</userinput>. Funktionen returnerar en kolumnvektor med de fyra lösningarna.'
}
notes={2076:'Ersatte rot med nollställe, klargjorde intervallets ändpunkter och angav iterationsgränsen och returvärdena konsekvent med de närliggande rotlösningsmetoderna.',2079:'Rättade syftningen och meningsbyggnaden, tydliggjorde konvergensvillkoret och tog bort den dubbla returnerar-konstruktionen.',2082:'Valde den idiomatiska formuleringen beräkna kvadratroten ur 10.',2086:'Rättade syftningen, förtydligade konvergensvillkoret och skrev om felaktigt formulerad returmening.',2092:'Förtydligade lösningsformeln och koefficientvektorn samt lade till tydligt subjekt för returvärdet.',2093:'Gjorde funktionsanropslistan till en fullständig mening.',2096:'Specificerade andragradsekvationens lösningsformel och gjorde meningsbyggnad och returvärde idiomatiska.',2100:'Specificerade fjärdegradsekvationens lösningsformel och gjorde meningsbyggnad och returvärde idiomatiska.'}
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
technical={2077,2081,2084,2088,2090,2091,2094,2095,2098,2099};rows=[]
for i in range(2076,2101):
 o=active[i-1];n=new[i-1];rows.append({'po_entry':i,'msgid':o.msgid,'current':o.msgstr,'proposed':n.msgstr,'changed':o.msgstr!=n.msgstr,'nontranslatable_code_example':i in technical,'reviewed':True,'review_note':notes.get(i,'Granskad mot aktuell engelska post och genius.xml i snapshot från samma upstream-commit. Markup, funktioner, kodexempel och tekniska identifierare kontrollerades.')})
for name,data in [('row-review-part-84.json',rows),('reviewed-changes-part-84.json',rows),('review-changes-part-84.json',[r for r in rows if r['changed']])]: (base/name).write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'reviewed':len(rows),'semantic':sum(not r['nontranslatable_code_example'] for r in rows),'technical':sum(r['nontranslatable_code_example'] for r in rows),'changed':sum(r['changed'] for r in rows)},ensure_ascii=False))
