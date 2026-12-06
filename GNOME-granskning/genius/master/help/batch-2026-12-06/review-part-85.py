import json,re
from pathlib import Path
import polib
base=Path(__file__).parent;g=base.parent;po_path=g/'genius.master.help.sv.reviewed.po';baseline=base/'review-baseline-part-85.po'
if not baseline.exists():baseline.write_bytes(po_path.read_bytes())
active=[e for e in polib.pofile(str(baseline)) if not e.obsolete];assert len(active)==2466
proposals={
2104:'Använd den klassiska, icke-adaptiva Runge–Kutta-metoden av fjärde ordningen för att numeriskt lösa y\'=f(x,y) med startvärdena <varname>x0</varname> och <varname>y0</varname> och fortsätt till <varname>x1</varname> i <varname>n</varname> steg. Funktionen returnerar <varname>y</varname>-värdet vid <varname>x1</varname>.',
2108:'Använd den klassiska, icke-adaptiva Runge–Kutta-metoden av fjärde ordningen för att numeriskt lösa y\'=f(x,y) med startvärdena <varname>x0</varname> och <varname>y0</varname> och fortsätt till <varname>x1</varname> i <varname>n</varname> steg. Funktionen returnerar en <userinput>n+1</userinput>×2-matris med <varname>x</varname>- och <varname>y</varname>-värdena. Resultatet kan användas som indata till <link linkend="gel-function-LinePlotDrawLine">LinePlotDrawLine</link> eller <link linkend="gel-function-LinePlotDrawPoints">LinePlotDrawPoints</link>.',
2115:'Beräkna det aritmetiska medelvärdet av elementen i en hel matris.',
2119:'Integralen av GaussFunction från 0 till <varname>x</varname> (arean under normalkurvan).',
2123:'Den normaliserade Gaussfördelningsfunktionen (normalkurvan).'
}
notes={2104:'Rättade konstruktionen om startvärden som går till x1 och ersatte inkrement med steg; standardiserade skrivningen Runge–Kutta-metoden.',2108:'Rättade meningen om startvärden och returvärde; ersatte inkrement med steg och gjorde indataanvändningen idiomatisk.',2115:'Förtydligade att det aritmetiska medelvärdet beräknas av matrisens element.',2119:'Rättade nominalfrasen Integral av till den grammatiskt korrekta Integralen av.',2123:'Rättade ordföljden och sammansättningen för Gaussfördelningsfunktionen.'}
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
technical={2102,2103,2106,2107,2112,2113,2117,2118,2121,2122,2124,2125};rows=[]
for i in range(2101,2126):
 o=active[i-1];n=new[i-1];rows.append({'po_entry':i,'msgid':o.msgid,'current':o.msgstr,'proposed':n.msgstr,'changed':o.msgstr!=n.msgstr,'nontranslatable_code_example':i in technical,'reviewed':True,'review_note':notes.get(i,'Granskad mot aktuell engelska post och genius.xml i snapshot från samma upstream-commit. Markup, funktioner, kodexempel och tekniska identifierare kontrollerades.')})
for name,data in [('row-review-part-85.json',rows),('reviewed-changes-part-85.json',rows),('review-changes-part-85.json',[r for r in rows if r['changed']])]: (base/name).write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'reviewed':len(rows),'semantic':sum(not r['nontranslatable_code_example'] for r in rows),'technical':sum(r['nontranslatable_code_example'] for r in rows),'changed':sum(r['changed'] for r in rows)},ensure_ascii=False))
