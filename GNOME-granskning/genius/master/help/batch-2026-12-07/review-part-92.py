import json,re
from pathlib import Path
import polib
base=Path(__file__).parent; g=base.parent; po_path=g/'genius.master.help.sv.reviewed.po'; baseline=base/'review-baseline-part-92.po'
active=[e for e in polib.pofile(str(baseline)) if not e.obsolete]; assert len(active)==2466
proposals={
2276:'LinePlotCParametric (funktion,t1,t2,tsteg,x1,x2,y1,y2)',
2277:'Rita en parametrisk funktion med komplexa värden som en linje. Först anges funktionen, som returnerar <computeroutput>x+iy</computeroutput>. Därefter kan gränserna för <varname>t</varname> anges som <userinput>t1,t2,tsteg</userinput> och sedan, valfritt, gränserna som <userinput>x1,x2,y1,y2</userinput>.',
2278:'Om gränserna inte anges används de som är inställda för tillfället (se <link linkend="gel-function-LinePlotWindow"><function>LinePlotWindow</function></link>). Om strängen "fit" i stället anges för x- och y-gränserna anpassas gränserna till grafens yttersta utbredning',
2282:'Rita en linje från <varname>x1</varname>,<varname>y1</varname> till <varname>x2</varname>,<varname>y2</varname>. Koordinaterna <varname>x1</varname>,<varname>y1</varname>, <varname>x2</varname>,<varname>y2</varname> kan ersättas med en <varname>n</varname>×2-matris för en längre polylinje. Vektorn <varname>v</varname> kan också vara en kolumnvektor med komplexa tal, alltså en <varname>n</varname>×1-matris där varje komplext tal motsvarar en punkt i planet.',
2283:'Ytterligare parametrar kan ange linjefärg, tjocklek, pilar, graffönster eller teckenförklaring. Lägg till en argumentsträng: <userinput>"color"</userinput>, <userinput>"thickness"</userinput>, <userinput>"window"</userinput>, <userinput>"arrow"</userinput> eller <userinput>"legend"</userinput>. Ange sedan färgen, tjockleken, fönstret som en 4-vektor, piltypen eller teckenförklaringen. (Argumenten "arrow" och "window" finns från och med version 1.0.6.)',
2284:'Om linjen ska behandlas som en fylld polygon kan du ange argumentet <userinput>"filled"</userinput> och färgen som ska användas. Funktionen finns från och med version 1.0.22.',
2285:'Färgen ska anges antingen som ett vanligt engelskt färgord som GTK känner igen, till exempel <userinput>"red"</userinput>, <userinput>"blue"</userinput> eller <userinput>"yellow"</userinput>, eller i RGB-format: <userinput>"#rgb"</userinput>, <userinput>"#rrggbb"</userinput> eller <userinput>"#rrrrggggbbbb"</userinput>. Bokstäverna r, g och b är hexadecimala siffror för färgens röda, gröna respektive blå komponent. Sedan version 1.0.18 kan färgen också anges som en reell vektor med de röda, gröna och blå komponenterna, där varje komponent är mellan 0 och 1, till exempel <userinput>[1.0,0.5,0.1]</userinput>.',
2286:'Fönstret anges som vanligt med <userinput>[x1,x2,y1,y2]</userinput>. Det kan också anges med strängen <userinput>"fit"</userinput>. Då anpassas x-intervallet exakt, och y-intervallet får fem procents marginal runt linjen.',
2287:'Pilen anges med <userinput>"origin"</userinput>, <userinput>"end"</userinput>, <userinput>"both"</userinput> eller <userinput>"none"</userinput>.',
2288:'Teckenförklaringen anges till sist som en sträng som kan visas i grafen, om teckenförklaringar skrivs ut.',
2290:'Till skillnad från många andra funktioner, som accepterar både kolumn- och radvektorer, måste punkter som anges som en vektor med komplexa värden alltid ges som en kolumnvektor. Det beror på att en radvektor kan vara tvetydig.',
2291:'Möjligheten att ange <varname>v</varname> som en kolumnvektor med komplexa tal finns från och med version 1.0.22.',
2295:'Rita en punkt vid <varname>x</varname>,<varname>y</varname>. Indata kan vara en <varname>n</varname>×2-matris med <varname>n</varname> olika punkter. Funktionen tar i stort sett samma argument som <link linkend="gel-function-LinePlotDrawLine">LinePlotDrawLine</link>. Vektorn <varname>v</varname> kan också vara en kolumnvektor med komplexa tal, alltså en <varname>n</varname>×1-matris där varje komplext tal motsvarar en punkt i planet.',
2296:'Ytterligare parametrar kan ange färg, tjocklek, graffönster eller teckenförklaring. Lägg till en argumentsträng: <userinput>"color"</userinput>, <userinput>"thickness"</userinput>, <userinput>"window"</userinput> eller <userinput>"legend"</userinput>. Ange sedan färgen, tjockleken, fönstret som en 4-vektor eller teckenförklaringen.',
2297:'Färgen ska anges antingen som ett vanligt engelskt färgord som GTK känner igen, till exempel <userinput>"red"</userinput>, <userinput>"blue"</userinput> eller <userinput>"yellow"</userinput>, eller i RGB-format: <userinput>"#rgb"</userinput>, <userinput>"#rrggbb"</userinput> eller <userinput>"#rrrrggggbbbb"</userinput>. Bokstäverna r, g och b är hexadecimala siffror för färgens röda, gröna respektive blå komponent. Färgen kan också anges som en reell vektor med de röda, gröna och blå komponenterna, där varje komponent är mellan 0 och 1.',
2299:'Till skillnad från många andra funktioner, som accepterar både kolumn- och radvektorer, måste punkter som anges som en vektor med komplexa värden alltid ges som en kolumnvektor. Det beror på att en radvektor kan vara tvetydig. Lägg därför märke till att den sista exempelraden transponerar vektorn <userinput>0:6</userinput> så att den blir en kolumnvektor.',
2300:'Tillgängligt från och med version 1.0.18. Möjligheten att ange <varname>v</varname> som en kolumnvektor med komplexa tal finns från och med version 1.0.22.'
}
notes={
2276:'Lokaliserade metavariablerna func och tinc som funktion och tsteg; matematiska variabler bevarades.',
2277:'Förbättrade ordföljd och uttrycket komplexvärd; lokaliserade metavariabeln tinc även i syntaxexemplet.',
2278:'Rättade satsfogning och versalisering efter parentes, och förtydligade betydelsen av fit.',
2282:'Bytte den missvisande termen polygontåg mot polylinje och förtydligade vektormatrisens dimensioner.',
2283:'Ersatte förklaring med teckenförklaring, bevarade termen 4-vektor och tog med källans versionsnot.',
2284:'Tog bort upprepningen fylld/fylld och gjorde versionsuppgiften idiomatisk.',
2285:'Rättade betydelse, ordföljd och färgkomponenternas böjning; bevarade RGB-syntaxen.',
2286:'Rättade meningsbyggnad och förtydligade vad fit gör med intervallen.',
2287:'Bytte pilspecifikation mot idiomatisk instruktion och behöll literalvärdena.',
2288:'Använder konsekvent GNOME-termen teckenförklaring.',
2290:'Kortade den tunga meningen, rättade syftningen och bevarade den tekniska skillnaden mellan vektorerna.',
2291:'Rättade grammatik och versionsformulering.',
2295:'Bytte förklaring mot teckenförklaring, rättade grammatik och tog bort den oidiomatiska frasen i stort sett samma indata.',
2296:'Använder konsekvent teckenförklaring och förbättrade instruktionens struktur.',
2297:'Rättade betydelse, ordföljd och färgkomponenternas böjning; bevarade RGB-syntaxen.',
2299:'Rättade skrivfelet kolumvektor, tog bort imperativet notera och beskrev transponeringen tydligt.',
2300:'Rättade grammatik och gjorde versionsuppgiften konsekvent.'}
blocks=re.split(r'(\n\s*\n)',baseline.read_text(encoding='utf-8')); pos=0; seen=set()
for bi,block in enumerate(blocks):
 if not block.strip(): continue
 try: one=polib.pofile(block)
 except Exception: continue
 if not one: continue
 e=one[0]
 if e.obsolete: continue
 pos+=1
 if pos not in proposals: continue
 m=re.search(r'(?m)^msgstr\s+"(?:[^"\\]|\\.)*"(?:\n"(?:[^"\\]|\\.)*")*',block); assert m,pos
 val=proposals[pos].replace('\\','\\\\').replace('"','\\"').replace('\n','\\n')
 blocks[bi]=block[:m.start()]+'msgstr "'+val+'"'+block[m.end():];seen.add(pos)
assert seen==set(proposals),(seen,set(proposals))
po_path.write_text(''.join(blocks),encoding='utf-8')
new=[e for e in polib.pofile(str(po_path)) if not e.obsolete]
technical={2279,2280,2281,2292,2293,2294}
rows=[]
for i in range(2276,2301):
 o=active[i-1]; n=new[i-1]
 rows.append({'po_entry':i,'msgid':o.msgid,'current':o.msgstr,'proposed':n.msgstr,'changed':o.msgstr!=n.msgstr,'nontranslatable_code_example':i in technical,'reviewed':True,'review_note':notes.get(i,'Granskad mot aktuell engelska post och genius.xml från upstream-commit cd4f69c499c3e5714b6d01a23403fbf4df912747; GEL-funktionsnamn, kodsyntax och tekniska värden kontrollerade.')})
for name,data in [('row-review-part-92.json',rows),('reviewed-changes-part-92.json',rows),('review-changes-part-92.json',[r for r in rows if r['changed']])]: (base/name).write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'reviewed':len(rows),'semantic':sum(not r['nontranslatable_code_example'] for r in rows),'technical':sum(r['nontranslatable_code_example'] for r in rows),'changed':sum(r['changed'] for r in rows)},ensure_ascii=False))
