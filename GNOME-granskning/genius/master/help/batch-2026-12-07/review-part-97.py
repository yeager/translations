from pathlib import Path
import json,re,polib
base=Path(__file__).parent;g=base.parent;po=g/'genius.master.help.sv.reviewed.po';baseline=base/'review-baseline-part-97.po';baseline.write_bytes(po.read_bytes())
active=[e for e in polib.pofile(str(baseline)) if not e.obsolete];assert len(active)==2466
proposals={
2402:'Det här är en direktöversättning av fakultetsfunktionen från manualsidan för <application>bc</application>. Syntaxen liknar den i <application>bc</application>, men i GEL returneras det sista uttrycket. Om funktionen <literal>return</literal> används i stället blir det: <_:programlisting-1/>',
2404:'Det enklaste sättet att definiera en fakultetsfunktion är att använda produktloopen så här. Den här varianten är inte bara kortast och snabbast, utan troligen också den mest lättlästa. <_:programlisting-1/>',
2405:'# Beräkna trappstegsformen för en matris\nfunction MyOwnREF(m) = (\n  if not IsMatrix(m) or not IsValueOnly(m) then\n    (error("MyOwnREF: argumentet är inte en matris som bara innehåller värden");bailout);\n  s := min(rows(m), columns(m));\n  i := 1;\n  d := 1;\n  while d &lt;= s and i &lt;= columns(m) do (\n\n    # Om möjligt ser vi till att pivotelementet inte är noll\n    # \n    if m@(d,i) == 0 then (\n      j := d+1;\n      while j &lt;= rows(m) do (\n        if m@(j,i) == 0 then\n          (j=j+1;continue);\n        a := m@(j,);\n        m@(j,) := m@(d,);\n        m@(d,) := a;\n        j := j+1;\n        break\n      )\n    );\n    if m@(d,i) == 0 then\n      (i:=i+1;continue);\n    \n    # Nu nollställs alla element under pivotelementet\n    # \n    j := d+1;\n    while j &lt;= rows(m)) do (\n      if m@(j,i) != 0 then (\n        m@(j,) := m@(j,)-(m@(j,i)/m@(d,i))*m@(d,)\n      );\n      j := j+1\n    );\n    m@(d,) := m@(d,) * (1/m@(d,i));\n    d := d+1;\n    i := i+1\n  );\n  m\n)\n',
2406:'Här följer ett större exempel. Det omdefinierar i stort sett den inbyggda funktionen <link linkend="gel-function-ref"><function>ref</function></link> för att beräkna trappstegsformen för en matris. Funktionen <function>ref</function> är inbyggd och mycket snabbare, men exemplet visar några av GEL:s mer avancerade funktioner. <_:programlisting-1/>',
2408:'Konfigurera <application>Genius Mathematics Tool</application> genom att välja <menuchoice><guimenu>Inställningar</guimenu> <guimenuitem>Alternativ</guimenuitem></menuchoice>. Utöver standardbibliotekets parametrar har räknaren flera grundläggande parametrar som styr hur den fungerar.',
2410:'Många av Genius inställningar är helt enkelt globala variabler som kan läsas av och tilldelas värden på samma sätt som vanliga variabler. I <xref linkend="genius-gel-variables"/> beskrivs hur du läser av och tilldelar värden till variabler. I <xref linkend="genius-gel-function-parameters"/> finns en lista över inställningar som kan ändras på det sättet.',
2412:'Du kan till exempel ställa in resultatets maximala antal siffror till 12 genom att skriva: <_:programlisting-1/>',
2421:'Ska fullständiga uttryck skrivas ut för icke-numeriska returvärden som är längre än en rad? (<link linkend="gel-function-FullExpressions"><function>FullExpressions</function></link>)',
2422:'<guilabel>Använd blandad form</guilabel>',
2423:'Ska bråk skrivas på blandad form, till exempel ”1 1/3” i stället för ”4/3”? (<link linkend="gel-function-MixedFractions"><function>MixedFractions</function></link>)',
2424:'<guilabel>Visa 0.0 för flyttal mindre än 10^-x (0 = visa aldrig som noll)</guilabel>',
2425:'Styr när små tal i utdata ska visas som noll. Det sker bara när närliggande tal är stora. Läs mer i dokumentationen för parametern <link linkend="gel-function-OutputChopExponent"><function>OutputChopExponent</function></link>.'
}
notes={2402:'Rättade idiomatik och tydliggjorde skillnaden i returvärde jämfört med bc.',2404:'Stramade upp meningen och bytte produktloopen enligt följande mot en naturligare formulering.',2405:'Rättade översättning av pivotelement och trappstegsform; översatte även kodkommentarer och felmeddelande men bevarade GEL-kod och identifierare.',2406:'Gjorde förklaringen idiomatisk och bytte komplexa funktioner mot avancerade funktioner.',2408:'Tog bort den upprepade menytexten och gjorde instruktionen direkt.',2410:'Rättade evaluera/tilldela till läsa av/tilldela värden och delade upp den långa meningen.',2412:'Gjorde exempelmeningen mer direkt.',2421:'Formulerade frågan idiomatiskt och tydliggjorde längdvillkoret.',2422:'Använde den svenska matematiska termen blandad form.',2423:'Förenklade formuleringen och konsekvent benämning.',2424:'Förklarade innebörden av att visa små flyttal som noll; bevarade 0.0 och 10^-x.',2425:'Ersatte det oidiomatiska klipps med en förklaring av vad funktionen gör.'}
technical={2401,2403,2411}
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
for i in range(2401,2426):
 o=active[i-1];n=new[i-1]
 rows.append({'po_entry':i,'msgid':o.msgid,'current':o.msgstr,'proposed':n.msgstr,'changed':o.msgstr!=n.msgstr,'nontranslatable_code_example':i in technical,'reviewed':True,'review_note':notes.get(i,'Granskad mot aktuell engelska post och genius.xml från upstream-commit cd4f69c499c3e5714b6d01a23403fbf4df912747; GEL-funktionsnamn, kodsyntax och tekniska värden kontrollerade.')})
for name,data in [('row-review-part-97.json',rows),('reviewed-changes-part-97.json',rows),('review-changes-part-97.json',[r for r in rows if r['changed']])]: (base/name).write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'reviewed':len(rows),'semantic':sum(not r['nontranslatable_code_example'] for r in rows),'technical':sum(r['nontranslatable_code_example'] for r in rows),'changed':sum(r['changed'] for r in rows)},ensure_ascii=False))
