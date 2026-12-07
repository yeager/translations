from pathlib import Path
import json,re,polib
base=Path(__file__).parent;g=base.parent;po=g/'genius.master.help.sv.reviewed.po';baseline=base/'review-baseline-part-95.po';baseline.write_bytes(po.read_bytes())
active=[e for e in polib.pofile(str(baseline)) if not e.obsolete];assert len(active)==2466
proposals={
2357:'Rita en yta utifrån data. Data anges som en n×3-matris där varje rad innehåller en x-, y- och z-koordinat. Data kan också anges som en vektor vars längd är delbar med 3 och som därmed innehåller tripplar av x-, y- och z-koordinater. Datamängden ska innehålla minst 3 punkter.',
2358:'Du kan också ange en etikett och, om du vill, gränserna. Om du inte anger gränser beräknas de utifrån data; då används inte inställningarna i <link linkend="gel-function-SurfacePlotWindow"><function>SurfacePlotWindow</function></link>. Ange gränserna uttryckligen om du vill använda andra värden. Om du inte anger någon etikett används en tom etikett.',
2361:'Här visas hur man ritar i polära koordinater, särskilt grafen för funktionen <userinput>-r^2 * theta</userinput>: <_:screen-1/>',
2367:'Rita en yta utifrån data i ett regelbundet rektangulärt rutnät. Data anges som en n×m-matris där raderna motsvarar x-koordinater och kolumnerna y-koordinater. x-intervallet delas in i n−1 lika stora delintervall och y-intervallet i m−1 lika stora delintervall. Gränserna <varname>x1</varname> och <varname>x2</varname> anger intervallet på x-axeln; <varname>y1</varname> och <varname>y2</varname> anger intervallet på y-axeln. Om du inte anger gränserna <varname>z1</varname> och <varname>z2</varname> beräknas de från data och motsvarar dess minsta respektive största värde.',
2368:'Du kan också ange en etikett. Om ingen etikett anges används en tom etikett.',
2369:'<prompt>genius&gt;</prompt> <userinput>SurfacePlotDataGrid([1,2;3,4],[0,1,0,1])</userinput>\n<prompt>genius&gt;</prompt> <userinput>SurfacePlotDataGrid(data,[-1,1,-1,1],"Mina data")</userinput>\n<prompt>genius&gt;</prompt> <userinput>d:=null; for i=1 to 20 do for j=1 to 10 do d@(i,j) = (0.1*i-1)^2-(0.1*j)^2;</userinput>\n<prompt>genius&gt;</prompt> <userinput>SurfacePlotDataGrid(d,[-1,1,0,1],"halv sadelyta")</userinput>\n',
2373:'Rita en linje från <varname>x1</varname>,<varname>y1</varname>,<varname>z1</varname> till <varname>x2</varname>,<varname>y2</varname>,<varname>z2</varname>. Koordinaterna <varname>x1</varname>,<varname>y1</varname>,<varname>z1</varname>, <varname>x2</varname>,<varname>y2</varname>,<varname>z2</varname> kan ersättas med en <varname>n</varname>×3-matris för en längre polylinje.',
2374:'Ytterligare parametrar kan ange linjefärg, tjocklek, graffönster eller teckenförklaring. Lägg till en argumentsträng: <userinput>"color"</userinput>, <userinput>"thickness"</userinput>, <userinput>"window"</userinput> eller <userinput>"legend"</userinput>. Ange sedan färgen, tjockleken, fönstret som en 6-vektor eller teckenförklaringen.',
2375:'Fönstret anges som vanligt med <userinput>[x1,x2,y1,y2,z1,z2]</userinput>, eller med strängen <userinput>"fit"</userinput>. Då ställs x-intervallet in exakt, medan y-intervallet får fem procents marginal runt linjen.'
}
notes={2357:'Förtydligade hur matrisens rader och vektorns tripplar motsvarar koordinater.',2358:'Delade upp den svårtolkade satsen och klargjorde att SurfacePlotWindow-inställningen inte används när gränser beräknas från data.',2361:'Gjorde förklaringen om polära koordinater mer idiomatisk.',2367:'Rättade förklaringen av rutnätets rader/kolumner och hur z-gränserna bestäms; förtydligade n−1 och m−1 delintervall.',2368:'Tog bort upprepningen av valfritt och lade till naturlig svensk ordföljd.',2369:'Översatte den användarsynliga etiketten "half a saddle" till "halv sadelyta".',2373:'Ersatte den missvisande termen polygontåg med polylinje och förtydligade koordinatlistan.',2374:'Ersatte förklaring med teckenförklaring och förbättrade instruktionens struktur.',2375:'Rättade meningsbyggnaden och förtydligade fit-inställningens effekt.'}
technical={2351,2353,2355,2360,2362,2363,2364,2370,2371,2372}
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
for i in range(2351,2376):
 o=active[i-1];n=new[i-1]
 rows.append({'po_entry':i,'msgid':o.msgid,'current':o.msgstr,'proposed':n.msgstr,'changed':o.msgstr!=n.msgstr,'nontranslatable_code_example':i in technical,'reviewed':True,'review_note':notes.get(i,'Granskad mot aktuell engelska post och genius.xml från upstream-commit cd4f69c499c3e5714b6d01a23403fbf4df912747; GEL-funktionsnamn, kodsyntax och tekniska värden kontrollerade.')})
for name,data in [('row-review-part-95.json',rows),('reviewed-changes-part-95.json',rows),('review-changes-part-95.json',[r for r in rows if r['changed']])]:
 (base/name).write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'reviewed':len(rows),'semantic':sum(not r['nontranslatable_code_example'] for r in rows),'technical':sum(r['nontranslatable_code_example'] for r in rows),'changed':sum(r['changed'] for r in rows)},ensure_ascii=False))
