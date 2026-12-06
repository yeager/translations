import json,re,polib
from pathlib import Path
base=Path(__file__).parent;g=base.parent;po=g/'genius.master.help.sv.reviewed.po';baseline=base/'review-baseline-part-69.po'
if not baseline.exists():
 baseline.write_text(po.read_text(encoding='utf-8'),encoding='utf-8')
parsed=polib.pofile(str(po));active=[e for e in parsed if not e.obsolete];assert len(active)==2466
proposals={
1702:'Beräkna determinanten för en matris.',
1707:'Beräkna matrisens trappstegsform genom Gausselimination på <varname>M</varname>, utan att eliminera element ovanför pivotelementen. Pivotraderna divideras så att pivotelementen blir 1.',
1712:'Beräkna matrisens reducerade trappstegsform genom Gauss–Jordan-elimination på <varname>M</varname>.',
1717:'Beräkna Catalan-talet med index <varname>n</varname>.',
1721:'Returnera alla kombinationer av k tal bland talen 1 till n som en vektor med vektorer. (Se även <link linkend="gel-function-NextCombination">NextCombination</link>)'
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
new=polib.pofile(str(po));assert len([e for e in new if not e.obsolete])==2466
technical={1704,1705,1709,1710,1715,1716,1719,1720,1723,1724}
notes={1702:'Bytte den mindre idiomatiska ”determinanten av” mot ”determinanten för” och använde beräkna för en matematisk operation.',1707:'Rättade begrepp och syntax; beskriver trappstegsformen genom Gausselimination utan att eliminera ovanför pivotelementen. M-markupen och pivotinformationen bevarades.',1712:'Rättade den oidiomatiska ”bakåtaddition” till den svenska metoden Gauss–Jordan-elimination och använde den etablerade termen reducerad trappstegsform.',1717:'Använde den svenska matematiktermen Catalan-tal och bevarade n som index i <varname>.',1721:'Förtydligade vilka tal som väljs och hur resultatet representeras; GEL-länken till NextCombination bevarades exakt.'}
rows=[]
for i in range(1701,1726):
 e=active[i-1];o=e.msgstr;v=proposals.get(i,o)
 rows.append({'po_entry':i,'msgid':e.msgid,'current':o,'proposed':v,'changed':o!=v,'nontranslatable_code_example':i in technical,'reviewed':True,'review_note':notes.get(i,'Länktext, alias, GEL-funktionsnamn, argument eller matematisk symbol kontrollerades mot aktuell källtext och bevarades.')})
for name,data in [('row-review-part-69.json',rows),('reviewed-changes-part-69.json',rows),('review-changes-part-69.json',[r for r in rows if r['changed']])]:
 (base/name).write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'entries':len(rows),'changed':sum(r['changed'] for r in rows),'visible':sum(not r['nontranslatable_code_example'] for r in rows),'technical':len(technical)}))
