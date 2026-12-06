import json,re,polib
from pathlib import Path
base=Path(__file__).parent;g=base.parent;po=g/'genius.master.help.sv.reviewed.po';baseline=base/'review-baseline-part-72.po'
if not baseline.exists(): baseline.write_text(po.read_text(encoding='utf-8'),encoding='utf-8')
parsed=polib.pofile(str(po));active=[e for e in parsed if not e.obsolete];base_active=[e for e in polib.pofile(str(baseline)) if not e.obsolete];assert len(active)==len(base_active)==2466
proposals={
 1777:'Returnera Pascals triangel som en matris. Matrisen är undertriangulär, har storleken (<varname>i</varname>+1)×(<varname>i</varname>+1) och motsvarar Pascals triangel efter <varname>i</varname> iterationer.',
 1781:'Returnera alla permutationer av <varname>k</varname> tal från 1 till <varname>n</varname> som en vektor med vektorer.',
 1786:'(Pochhammer) Stigande fakultet: (n)_k = n(n+1)...(n+(k-1)).'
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
technical={1776,1779,1780,1783,1784,1788,1789,1793,1794,1798,1799}
notes={1777:'Rättade ”nedåt diagonal matris” till den svenska linjäralgebratermen undertriangulär matris och tog bort överflödig hjälpverbskonstruktion; dimension och iterationsantal bevarades.',1781:'Rättade den mindre idiomatiska ”vektor av vektorer” till ”vektor med vektorer”; k, n och permutationsmängden bevarades.',1786:'Återställde tre ASCII-punkter i formeln så att den matematiska notationen överensstämmer exakt med källan.'}
rows=[]
for i in range(1776,1801):
 e=active[i-1];old=base_active[i-1];o=old.msgstr;v=proposals.get(i,o)
 rows.append({'po_entry':i,'msgid':e.msgid,'current':o,'proposed':v,'changed':o!=v,'nontranslatable_code_example':i in technical,'reviewed':True,'review_note':notes.get(i,'Länktext, alias, GEL-funktionsnamn, argument eller matematisk symbol kontrollerades mot aktuell källtext och bevarades.')})
for name,data in [('row-review-part-72.json',rows),('reviewed-changes-part-72.json',rows),('review-changes-part-72.json',[r for r in rows if r['changed']])]: (base/name).write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'entries':len(rows),'changed':sum(r['changed'] for r in rows),'visible':sum(not r['nontranslatable_code_example'] for r in rows),'technical':len(technical)}))
