import json,re,polib
from pathlib import Path
base=Path(__file__).parent
g=base.parent
po=g/'genius.master.help.sv.reviewed.po'
baseline=base/'review-baseline-part-64.po'
baseline.write_text(po.read_text(encoding='utf-8'),encoding='utf-8')
parsed=polib.pofile(str(po));active=[e for e in parsed if not e.obsolete]
assert len(active)==2466
proposals={
1576:'Det här är LU-faktorisering av en matris, även känd som Crout- och/eller Cholesky-reduktion. (ISBN 0-201-11577-8 s. 99–103) Den övre triangulära matrisen har ettor på diagonalen. Detta är inte Doolittles metod, där den undre triangulära matrisen har ettor på diagonalen.',
1577:'Alla matriser har inte en LU-faktorisering. Exempelvis saknar <userinput>[0,1;1,0]</userinput> en sådan. I så fall returnerar funktionen <constant>false</constant> och sätter <varname>L</varname> och <varname>U</varname> till <constant>null</constant>.',
1581:'Hämta minoren för rad <varname>i</varname> och kolumn <varname>j</varname> i en matris.',
1585:'Returnera de kolumner i en matris som inte är pivotkolumner.',
1592:'Hämta matrisens nollrum, det vill säga kärnan till den linjära avbildning som matrisen representerar. Resultatet är en matris vars kolumnrum är <varname>T</varname>s nollrum.',
1597:'Hämta matrisens nullitet, det vill säga nollrummets dimension, som också är dimensionen av kärnan till <varname>M</varname>.'}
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
technical={1579,1580,1583,1584,1586,1587,1590,1591,1594,1595,1599,1600}
notes={
1576:'Rättade termerna för triangulära matriser och beskrev diagonalposterna som ettor; rättade sidangivelsen och gjorde metodjämförelsen idiomatisk.',
1577:'Delade upp den svårbegripliga meningen och klargjorde att exemplet saknar LU-faktorisering; alla GEL-taggar, konstanter och variabelnamn bevarades.',
1581:'Gjorde i- och j-indexens roller tydliga som rad och kolumn i minoren; argumentnamnen bevarades.',
1585:'Rättade ordföljd och preposition i beskrivningen av kolumner som inte är pivotkolumner.',
1592:'Rättade prepositioner och satsfogning och gjorde kopplingen mellan matrisens nollrum och dess kolonnrum tydligare; T bevarades.',
1597:'Rättade prepositioner och tog bort den upprepade, kantiga konstruktionen; M bevarades.'}
rows=[]
for i in range(1576,1601):
 e=active[i-1];o=e.msgstr;v=proposals.get(i,o);code=i in technical
 rows.append({'po_entry':i,'msgid':e.msgid,'current':o,'proposed':v,'changed':o!=v,'nontranslatable_code_example':code,'reviewed':True,'review_note':notes.get(i,'Länktext, beskrivande löptext, teknisk GEL-identifierare eller signatur; granskad i sammanhang och bevarad.')})
for name,data in [('row-review-part-64.json',rows),('reviewed-changes-part-64.json',rows),('review-changes-part-64.json',[r for r in rows if r['changed']])]:
 (base/name).write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'entries':len(rows),'changed':sum(r['changed'] for r in rows),'visible':len(rows)-len(technical),'technical':len(technical)}))
