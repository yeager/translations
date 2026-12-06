import json,re,polib
from pathlib import Path
base=Path(__file__).parent;g=base.parent;po=g/'genius.master.help.sv.reviewed.po';baseline=base/'review-baseline-part-71.po'
if not baseline.exists(): baseline.write_text(po.read_text(encoding='utf-8'),encoding='utf-8')
parsed=polib.pofile(str(po));active=[e for e in parsed if not e.obsolete];base_active=[e for e in polib.pofile(str(baseline)) if not e.obsolete];assert len(active)==len(base_active)==2466
proposals={
 1758:'Hofstadters funktion q(n) definieras av q(1)=1, q(2)=1, q(n)=q(n-q(n-1))+q(n-q(n-2)).',
 1759:'Se <ulink url="https://en.wikipedia.org/wiki/Hofstadter_sequence">Wikipedia</ulink> för mer information. Talföljden är <ulink url="https://oeis.org/A005185">A005185 i OEIS</ulink>.',
 1761:'LinearRecursiveSequence (startvärden,kombinationsregel,n)',
 1762:'Beräkna en linjärt rekursiv talföljd med Galois-stegning.',
 1764:'Multinomial (v,argument...)',
 1765:'Funktionen tar en vektor med <varname>k</varname> icke-negativa heltal och beräknar multinomialkoefficienten. Den är koefficienten till termen med motsvarande exponenter i det homogena polynomet med <varname>k</varname> variabler.',
 1767:'Formeln för <userinput>Multinomial(a,b,c)</userinput> kan skrivas så här: <_:programlisting-1/> Med andra ord: för två element är <userinput>Multinomial(a,b)</userinput> samma som <userinput>Binomial(a+b,a)</userinput> eller <userinput>Binomial(a+b,b)</userinput>.',
 1771:'Returnera den kombination som följer efter v i anropet till Combinations. Den första kombinationen ska vara <userinput>[1:k]</userinput>. Funktionen är användbar när du behöver gå igenom många kombinationer och inte vill använda minne för att lagra dem alla.',
 1774:'Med Combinations skriver man vanligen en slinga som: <_:screen-1/> Med NextCombination kan slingan i stället se ut så här: <_:screen-2/> Se även <link linkend="gel-function-Combinations">Combinations</link>.'
}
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
technical={1751,1752,1756,1757,1760,1763,1766,1769,1770,1772,1773,1775}
notes={1758:'Rättade satsen så att funktionen beskrivs med ett fullständigt, idiomatiskt predikat; den rekursiva definitionen bevarades exakt.',1759:'Använde den svenska matematiktermen talföljd i stället för det mindre idiomatiska ”sekvens”.',1761:'Lokaliserade metavariablerna seed_values och combining_rule till startvärden och kombinationsregel; funktionsnamnet och n bevarades.',1762:'Använde den matematiskt idiomatiska termen linjärt rekursiv talföljd.',1764:'Lokaliserade den beskrivande metavariabeln arg till argument; v och funktionsnamnet bevarades.',1765:'Förtydligade att vektorn innehåller k heltal och att koefficienten hör till termen med motsvarande exponenter i ett homogent polynom.',1767:'Rättade ordföljd och hypotetisk formulering; samtliga GEL-uttryck och programlistningsplatshållaren bevarades.',1771:'Rättade fragment och saknad bestämd form, lade till korrekt funktionsnamn och behöll kombinationsuttrycket exakt.',1774:'Gjorde instruktionen mer direkt och idiomatisk; Combinations/NextCombination-namnen, skärmplatshållare och länk behölls.'}
rows=[]
for i in range(1751,1776):
 e=active[i-1];old=base_active[i-1];o=old.msgstr;v=proposals.get(i,o)
 rows.append({'po_entry':i,'msgid':e.msgid,'current':o,'proposed':v,'changed':o!=v,'nontranslatable_code_example':i in technical,'reviewed':True,'review_note':notes.get(i,'Länktext, alias, GEL-funktionsnamn, argument eller matematisk symbol kontrollerades mot aktuell källtext och bevarades.')})
for name,data in [('row-review-part-71.json',rows),('reviewed-changes-part-71.json',rows),('review-changes-part-71.json',[r for r in rows if r['changed']])]: (base/name).write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'entries':len(rows),'changed':sum(r['changed'] for r in rows),'visible':sum(not r['nontranslatable_code_example'] for r in rows),'technical':len(technical)}))
