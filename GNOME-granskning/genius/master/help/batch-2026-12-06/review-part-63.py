import json,re,polib
from pathlib import Path
base=Path(__file__).parent;g=base.parent;po=g/'genius.master.help.sv.reviewed.po';baseline=base/'review-baseline-part-63.po';baseline.write_text(po.read_text(encoding='utf-8'),encoding='utf-8')
parsed=polib.pofile(str(po));active=[e for e in parsed if not e.obsolete];assert len(active)==2466
proposals={
1552:'En matris är skevhermitesk om dess konjugattransponat är lika med den ursprungliga matrisen med omvänt tecken.',
1556:"En matris är unitär om både <userinput>M'*M</userinput> och <userinput>M*M'</userinput> är lika med identitetsmatrisen.",
1565:'Hämta kärnan (nollrummet) till en linjär avbildning.',
1570:'Beräkna Kroneckerprodukten (tensorprodukten i standardbasen) av två matriser.',
1575:'Beräkna LU-faktoriseringen av <varname>A</varname>, det vill säga bestäm en undre triangulär matris och en övre triangulär matris vars produkt är <varname>A</varname>. Lagra resultatet i <varname>L</varname> och <varname>U</varname>; de ska vara referenser. Funktionen returnerar <constant>true</constant> om den lyckas. Anta till exempel att <varname>A</varname> är en kvadratisk matris. När du har kört <_:screen-1/> finns den undre matrisen lagrad i variabeln <varname>L</varname> och den övre i variabeln <varname>U</varname>.'}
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
new=polib.pofile(str(po));assert len([e for e in new if not e.obsolete])==2466
technical={1551,1554,1555,1558,1559,1563,1564,1567,1568,1572,1573,1574}
notes={1552:'Rättade satsfogning och återgav villkoret direkt; termen skevhermitesk följer Genius-TM.',1556:'Förtydligade att båda matrismultiplikationerna ska ge identitetsmatrisen; uttrycken bevarades exakt.',1565:'Rättade prepositionen till ”kärnan till en linjär avbildning”.',1570:'Rättade bestämd form i förklaringen: tensorprodukten i standardbasen.',1575:'Rättade triangelmatrisernas benämningar, satsbyggnad och funktionens returvärde; bevarade A/L/U, GEL-kommandot, taggar och konstanten true.'}
rows=[]
for i in range(1551,1576):
 e=active[i-1];o=e.msgstr;v=proposals.get(i,o);code=i in technical
 rows.append({'po_entry':i,'msgid':e.msgid,'current':o,'proposed':v,'changed':o!=v,'nontranslatable_code_example':code,'reviewed':True,'review_note':notes.get(i,'Teknisk GEL-funktionsidentifierare, signatur eller kodexempel; bevarad exakt.')})
(base/'row-review-part-63.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n');(base/'reviewed-changes-part-63.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n');(base/'review-changes-part-63.json').write_text(json.dumps([r for r in rows if r['changed']],ensure_ascii=False,indent=2)+'\n')
