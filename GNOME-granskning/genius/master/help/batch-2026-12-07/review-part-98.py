from pathlib import Path
import json,re,polib
base=Path(__file__).parent;g=base.parent;po=g/'genius.master.help.sv.reviewed.po';baseline=base/'review-baseline-part-98.po';baseline.write_bytes(po.read_bytes())
active=[e for e in polib.pofile(str(baseline)) if not e.obsolete];assert len(active)==2466
proposals={
2426:'<guilabel>Visa små tal som noll endast när ett annat tal är större än 10^-x</guilabel>',
2427:'Styr när små tal i utdata ska visas som noll. Alternativet ställs in med parametern <link linkend="gel-function-OutputChopWhenExponent"><function>OutputChopWhenExponent</function></link>. Läs mer i dokumentationen för parametern <link linkend="gel-function-OutputChopExponent"><function>OutputChopExponent</function></link>.',
2428:'<guilabel>Kom ihåg utdatainställningarna mellan sessioner</guilabel>',
2429:'Ska inställningarna i ramen <guilabel>Utdatainställningar för tal/uttryck</guilabel> sparas till nästa session? Detta gäller inte ramen <guilabel>Utdatainställningar för fel/information</guilabel>.',
2430:'Om rutan inte är markerad används standardinställningarna eller tidigare sparade inställningar varje gång Genius startar. Inställningarna sparas när sessionen avslutas. Om du vill ändra standardinställningarna markerar du rutan, startar om <application>Genius matematikverktyg</application> och avmarkerar den sedan igen.',
2432:'Om alternativet är aktiverat visas felmeddelandena i en separat dialogruta. Annars skrivs de ut i konsolen.',
2434:'Om alternativet är aktiverat visas informationsmeddelandena i en separat dialogruta. Annars skrivs de ut i konsolen.',
2436:'Det maximala antalet fel som returneras vid en beräkning (<link linkend="gel-function-MaxErrors"><function>MaxErrors</function></link>). Om värdet är 0 returneras alltid alla fel. Om en loop orsakar många fel är det vanligtvis svårt att få en överblick över fler än några få. En lång fellista är därför sällan till hjälp.',
2437:'Utöver dessa inställningar finns det några som bara kan ändras i arbetsytans konsol. För andra inställningar som kan påverka utdata, se <xref linkend="genius-gel-function-parameters"/>.',
2439:'Basen som används när heltal skrivs ut',
2441:'En sträng som kan vara <literal>"normal"</literal>, <literal>"latex"</literal>, <literal>"mathml"</literal> eller <literal>"troff"</literal>. Den styr hur matriser (och eventuellt annat) skrivs ut och är användbar när du vill klistra in resultat i dokument. Standardformatet Normal är läsbart för människor och används i <application>Genius matematikverktyg</application>. De andra formaten används för sättning med LaTeX, MathML (XML) eller Troff.',
2443:'<guilabel>Precision för flyttal</guilabel>',
2444:'Precisionen för flyttal, angiven i bitar (<link linkend="gel-function-FloatPrecision"><function>FloatPrecision</function></link>). Ändringen påverkar bara storheter som beräknas efteråt. Värden som redan har lagrats i variabler behåller sin tidigare precision. Om du vill ha högre precision måste du beräkna om dem. Systemkonstanter som <link linkend="gel-function-pi"><function>pi</function></link> och <link linkend="gel-function-e"><function>e</function></link> är undantag.',
2445:'<guilabel>Kom ihåg precisionsinställningen mellan sessioner</guilabel>',
2446:'Ska precisionsinställningen sparas till nästa session? Om rutan inte är markerad används standardinställningen eller en tidigare sparad inställning varje gång Genius startar. Inställningarna sparas när sessionen avslutas. Om du vill ändra standardinställningen markerar du rutan, startar om Genius och avmarkerar den sedan igen.',
2448:'Terminalen är konsolen i arbetsytan.',
2449:'<guilabel>Antal rader i terminalens rullningshistorik</guilabel>',
2450:'Antal rader som sparas i terminalens rullningshistorik.'
}
notes={2426:'Gjorde förklaringen av OutputChopWhenExponent tydlig i relation till nollvisning.',2427:'Rättade klipps och gjorde sambandet mellan de två parametrarna tydligare.',2428:'Gjorde sammansättningen idiomatisk.',2429:'Bytte kommas ihåg till sparas och rättade ordföljden.',2430:'Ersatte ej ikryssad/kryssa i med direkt svenska instruktioner.',2432:'Rättade den opersonliga konstruktionen och tydliggjorde vad som visas var.',2434:'Rättade den opersonliga konstruktionen och undvek onödig upprepning.',2436:'Bytte evaluering mot beräkning, gjorde felslingan begriplig och stramade åt slutet.',2437:'Tog bort dubbleringen inställningar/inställningar och förenklade hänvisningen.',2439:'Rättade svensk ordföljd.',2441:'Rättade meningsbyggnad, normal stil och textsättning; bevarade formatsträngar.',2443:'Gjorde termen mer naturlig på svenska.',2444:'Rättade flera direktöversatta uttryck och tydliggjorde när omräkning krävs.',2445:'Gjorde sammansättningen idiomatisk.',2446:'Rättade kommas ihåg, ej ikryssad och kryssa i samt versalisering av produktnamnet.',2448:'Gjorde meningen kortare och naturligare.',2449:'Förtydligade vad raderna avser i terminalen.',2450:'Gjorde frasen fullständig och konsekvent med terminalens rullningshistorik.'}
technical={2438,2440}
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
for i in range(2426,2451):
 o=active[i-1];n=new[i-1]
 rows.append({'po_entry':i,'msgid':o.msgid,'current':o.msgstr,'proposed':n.msgstr,'changed':o.msgstr!=n.msgstr,'nontranslatable_code_example':i in technical,'reviewed':True,'review_note':notes.get(i,'Granskad mot aktuell engelska post och genius.xml från upstream-commit cd4f69c499c3e5714b6d01a23403fbf4df912747; identifierare och tekniska värden kontrollerade.')})
for name,data in [('row-review-part-98.json',rows),('reviewed-changes-part-98.json',rows),('review-changes-part-98.json',[r for r in rows if r['changed']])]: (base/name).write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'reviewed':len(rows),'semantic':sum(not r['nontranslatable_code_example'] for r in rows),'technical':sum(r['nontranslatable_code_example'] for r in rows),'changed':sum(r['changed'] for r in rows)},ensure_ascii=False))
