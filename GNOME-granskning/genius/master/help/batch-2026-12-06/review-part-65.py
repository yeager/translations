import json,re,polib
from pathlib import Path
base=Path(__file__).parent;g=base.parent;po=g/'genius.master.help.sv.reviewed.po';baseline=base/'review-baseline-part-65.po';assert baseline.exists()
parsed=polib.pofile(str(po));active=[e for e in parsed if not e.obsolete];assert len(active)==2466
proposals={
1604:'Returnera matrisens pivotkolumner, det vill säga kolumnerna med en ledande etta i radreducerad trappstegsform. Funktionen returnerar även raden där varje pivot finns.',
1607:'Projicera vektorn <varname>v</varname> på underrummet <varname>W</varname> med avseende på den inre produkt som definieras av <varname>B</varname>. Om <varname>B</varname> inte anges används den standardmässiga hermiteska inre produkten. <varname>B</varname> kan antingen vara en seskvilinjär funktion med två argument eller en matris som definierar en seskvilinjär form.',
1611:'Beräkna QR-faktoriseringen av en kvadratisk matris <varname>A</varname>. Funktionen returnerar den övre triangulära matrisen <varname>R</varname> och lagrar den ortogonala (unitära) matrisen i <varname>Q</varname>. <varname>Q</varname> ska vara en referens om du vill få ut den ortogonala matrisen, eller <constant>null</constant> om du inte vill ha den som utdata. Till exempel: <_:screen-1/> Efter körningen finns den övre triangulära matrisen lagrad i variabeln <varname>R</varname> och den ortogonala (unitära) matrisen i variabeln <varname>Q</varname>.',
1612:'Se <ulink url="https://en.wikipedia.org/wiki/QR_decomposition">Wikipedia</ulink>, <ulink url="http://planetmath.org/QRDecomposition">Planetmath</ulink> eller <ulink url="http://mathworld.wolfram.com/QRDecomposition.html">Mathworld</ulink> för mer information.',
1615:'Returnera Rayleigh-kvoten (även kallad Rayleigh–Ritz-kvoten eller Rayleigh-förhållandet) för en matris och en vektor.',
1618:'RayleighQuotientIteration (A,x,epsilon,maxiter,vecref)',
1619:'Hitta egenvärdena för <varname>A</varname> med Rayleigh-kvotiterationsmetoden. <varname>x</varname> är en uppskattning av en egenvektor och kan vara slumpmässig. Den bör ha en nollskild imaginärdel för att iterationen ska kunna hitta komplexa egenvärden. Algoritmen kör högst <varname>maxiter</varname> iterationer och returnerar <constant>null</constant> om ett egenvärde inte kan beräknas med felet mindre än <varname>epsilon</varname>. <varname>vecref</varname> ska vara <constant>null</constant> eller en referens till variabeln där egenvektorn ska lagras.',
1620:'Se <ulink url="http://planetmath.org/RayleighQuotient">Planetmath</ulink> för mer information om Rayleigh-kvoten.',
1624:'Hämta matrisens rang.'}
def quote(s):return '"'+s.replace('\\','\\\\').replace('"','\\"').replace('\n','\\n')+'"'
blocks=re.split(r'(\n\s*\n)',baseline.read_text(encoding='utf-8'));seen=set()
for bi,block in enumerate(blocks):
 if not block.strip():continue
 try:pp=polib.pofile(block)
 except Exception:continue
 if not pp:continue
 e=pp[0];idx=next((i+1 for i,x in enumerate(active) if x.msgid==e.msgid and x.msgctxt==e.msgctxt),None)
 if idx not in proposals:continue
 m=re.search(r'(?m)^msgstr\s+"(?:[^"\\]|\\.)*"(?:\n"(?:[^"\\]|\\.)*")*',block);assert m,idx
 blocks[bi]=block[:m.start()]+'msgstr '+quote(proposals[idx])+block[m.end():];seen.add(idx)
assert seen==set(proposals),(seen,set(proposals));po.write_text(''.join(blocks),encoding='utf-8')
new=polib.pofile(str(po));active_new=[e for e in new if not e.obsolete];assert len(active_new)==2466
technical={1602,1603,1605,1606,1608,1609,1610,1613,1614,1617,1618,1621,1622}
notes={1604:'Rättade satsfogningen och gjorde tydligt vad funktionen returnerar; pivotkolumner och ledande etta beskrivs mer idiomatiskt.',1607:'Översatte kvarlämnat engelskt ord, rättade riktningen för projektion och använde etablerade svenska termer för hermitesk inre produkt och seskvilinjär form; variabelnamnen bevarades.',1611:'Rättade triangulärmatrisens term och fragmentariska satser. Källkoden bekräftar att R returneras och Q lagras via referens; förtydligade null-fallet och bevarade alla exempel/argument.',1612:'Tog bort den upprepade konjunktionen i listan med tre länkar; länkar och namn bevarades.',1615:'Rättade preposition och etablerade Rayleigh-kvot-termen; återgav alla synonymuppgifter i källan.',1618:'Återställde det faktiska GEL-argumentet vecref i funktionssignaturen; källkod och källdokumentation använder exakt detta namn.',1619:'Rättade ”vekref” till det faktiska argumentnamnet vecref, förbättrade syntax och precision i felvillkoret; tekniska variabler och taggar bevarades.',1620:'Gjorde termen Rayleigh-kvot konsekvent med den svenska facktermen.',1624:'Rättade uttrycket till den idiomatiska matematiska termen ”matrisens rang”.'}
rows=[]
for i in range(1601,1626):
 e=active[i-1];o=e.msgstr;v=proposals.get(i,o);code=i in technical
 rows.append({'po_entry':i,'msgid':e.msgid,'current':o,'proposed':v,'changed':o!=v,'nontranslatable_code_example':code,'reviewed':True,'review_note':notes.get(i,'Länktext, beskrivande löptext, teknisk GEL-identifierare eller signatur; granskad i sammanhang och bevarad.')})
for name,data in [('row-review-part-65.json',rows),('reviewed-changes-part-65.json',rows),('review-changes-part-65.json',[r for r in rows if r['changed']])]:
 (base/name).write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'entries':len(rows),'changed':sum(r['changed'] for r in rows),'visible':len(rows)-len(technical),'technical':len(technical),'technical_changes':[r['po_entry'] for r in rows if r['changed'] and r['nontranslatable_code_example']]}))
