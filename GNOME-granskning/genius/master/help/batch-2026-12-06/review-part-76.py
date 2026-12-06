import json, re
from pathlib import Path
import polib
base=Path(__file__).parent
g=base.parent
po_path=g/'genius.master.help.sv.reviewed.po'
baseline=base/'review-baseline-part-76.po'
if not baseline.exists(): baseline.write_bytes(po_path.read_bytes())
active=[e for e in polib.pofile(str(baseline)) if not e.obsolete]
assert len(active)==2466
proposals={
 1876:'Beräknar gränsvärdet för en reellvärd funktion vid x0 genom att närma sig x0 från både vänster och höger.',
 1879:'Numerisk integration med mittpunktsregeln på intervallet [a,b], indelat i n delintervall.',
 1880:'Argumentet <varname>n</varname> är valfritt från och med version 1.0.28.',
 1884:'Försök beräkna derivatan numeriskt.',
 1887:'Returnera en vektor med två vektorer, <userinput>[a,b]</userinput>, där <varname>a</varname> innehåller Fourierseriens cosinuskoefficienter och <varname>b</varname> dess sinuskoefficienter för <function>f</function>. Funktionen har halvperioden <varname>L</varname>, det vill säga den definieras på <userinput>[-L,L]</userinput> och utvidgas periodiskt. Koefficienterna beräknas numeriskt upp till den <varname>N</varname>:e harmoniska termen med numerisk integration via <link linkend="gel-function-NumericalIntegral"><function>NumericalIntegral</function></link>.',
 1890:'Returnera en funktion som motsvarar Fourierserien för <function>f</function> med halvperioden <varname>L</varname> (funktionen definieras på <userinput>[-L,L]</userinput> och utvidgas periodiskt). Koefficienterna beräknas numeriskt upp till den <varname>N</varname>:e harmoniska termen. Serien är en reell trigonometrisk serie av sinus- och cosinustermer. Koefficienterna beräknas med numerisk integration via <link linkend="gel-function-NumericalIntegral"><function>NumericalIntegral</function></link>.',
 1893:'Returnera en vektor med koefficienterna i cosinus-Fourierserien för <function>f</function>, med halvperioden <varname>L</varname>. Funktionen <function>f</function> definieras på <userinput>[0,L]</userinput>; dess jämna periodiska utvidgning används för att beräkna Fourierserien, som bara innehåller cosinustermer. Beräkningen går upp till den <varname>N</varname>:e harmoniska termen. Koefficienterna beräknas med numerisk integration via <link linkend="gel-function-NumericalIntegral"><function>NumericalIntegral</function></link>. Observera att <userinput>a@(1)</userinput> är konstantkoefficienten! Det innebär att <userinput>a@(n)</userinput> motsvarar termen <userinput>cos(x*(n-1)*pi/L)</userinput>.',
 1897:'Returnera en funktion som motsvarar cosinus-Fourierserien för <function>f</function>, med halvperioden <varname>L</varname>. Funktionen <function>f</function> definieras på <userinput>[0,L]</userinput>; dess jämna periodiska utvidgning används för att beräkna Fourierserien, som bara innehåller cosinustermer. Beräkningen går upp till den <varname>N</varname>:e harmoniska termen. Koefficienterna beräknas med numerisk integration via <link linkend="gel-function-NumericalIntegral"><function>NumericalIntegral</function></link>.',
 1900:'Returnera en vektor med koefficienterna i sinus-Fourierserien för <function>f</function>, med halvperioden <varname>L</varname>. Funktionen <function>f</function> definieras på <userinput>[0,L]</userinput>; dess udda periodiska utvidgning används för att beräkna Fourierserien, som bara innehåller sinustermer. Beräkningen går upp till den <varname>N</varname>:e harmoniska termen. Koefficienterna beräknas med numerisk integration via <link linkend="gel-function-NumericalIntegral"><function>NumericalIntegral</function></link>.'
}
notes={
 1876:'Slog ihop den tvåsidiga gränsvärdesberäkningen till en idiomatisk svensk mening och behöll att gränsvärdet prövas från båda håll.',
 1879:'Formulerade beskrivningen som numerisk integration med mittpunktsregeln; behöll intervallet och antalet delintervall.',
 1880:'La till att n är ett argument och använde den naturliga tidsfrasen ”från och med”.',
 1884:'Gjorde den engelska uppmaningen idiomatisk på svenska och behöll numerisk beräkning av derivatan.',
 1887:'Rättade satsbyggnad och gjorde vektorernas innehåll och periodiska utvidgning tydliga. Översatte nth harmonic som ”N:e harmoniska termen”, så det inte förväxlas med en överton. Bevarade alla DocBook-taggar, uttryck och funktionslänkar.',
 1890:'Rättade satsbyggnad och gjorde typen av Fourierserie tydlig. Använde ”N:e harmoniska termen” i stället för ”N:e deltonen”; en delton/överton har en annan numrering. Bevarade alla DocBook-taggar, uttryck och funktionslänkar.',
 1893:'Rättade satsfogningarna och beskrev den jämna periodiska utvidgningen direkt. Använde ”N:e harmoniska termen” för att inte blanda ihop harmonisk ordning med övertoner. Bevarade alla DocBook-taggar och GEL-uttryck.',
 1897:'Rättade satsfogningarna och beskrev den jämna periodiska utvidgningen direkt. Använde ”N:e harmoniska termen” för att inte blanda ihop harmonisk ordning med övertoner. Bevarade alla DocBook-taggar och GEL-uttryck.',
 1900:'Rättade satsfogningarna och beskrev den udda periodiska utvidgningen direkt. Använde ”N:e harmoniska termen” för att inte blanda ihop harmonisk ordning med övertoner. Bevarade alla DocBook-taggar och GEL-uttryck.'
}
# Replace only the msgstr field in each selected original block to retain PO formatting.
blocks=re.split(r'(\n\s*\n)',baseline.read_text(encoding='utf-8'))
seen=set();pos=0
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
 assert m,pos
 val=proposals[pos].replace('\\','\\\\').replace('"','\\"').replace('\n','\\n')
 blocks[bi]=block[:m.start()]+'msgstr "'+val+'"'+block[m.end():]
 seen.add(pos)
assert seen==set(proposals),(seen,set(proposals))
po_path.write_text(''.join(blocks),encoding='utf-8')
reviewed=[e for e in polib.pofile(str(po_path)) if not e.obsolete]
rows=[]
for i in range(1876,1901):
 old=active[i-1];new=reviewed[i-1]
 rows.append({'po_entry':i,'msgid':old.msgid,'current':old.msgstr,'proposed':new.msgstr,'changed':old.msgstr!=new.msgstr,'nontranslatable_code_example':i in {1877,1878,1881,1882,1885,1886,1888,1889,1891,1892,1895,1896,1898,1899},'reviewed':True,'review_note':notes.get(i,'Granskad mot aktuell engelska källtext i C/genius.xml. DocBook-markup, länk, GEL-identifierare och teknisk form kontrollerades och bevarades.')})
for name,data in [('row-review-part-76.json',rows),('reviewed-changes-part-76.json',rows),('review-changes-part-76.json',[r for r in rows if r['changed']])]:
 (base/name).write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'reviewed':len(rows),'semantic':sum(not r['nontranslatable_code_example'] for r in rows),'technical':sum(r['nontranslatable_code_example'] for r in rows),'changed':sum(r['changed'] for r in rows)},ensure_ascii=False))
