import json,re,polib
from pathlib import Path
base=Path(__file__).parent;g=base.parent;po=g/'genius.master.help.sv.reviewed.po';baseline=base/'review-baseline-part-66.po';baseline.write_text(po.read_text(encoding='utf-8'),encoding='utf-8')
parsed=polib.pofile(str(po));active=[e for e in parsed if not e.obsolete];assert len(active)==2466
proposals={
1628:'Rossermatrisen är ett klassiskt testproblem för symmetriska egenvärdesproblem.',
1630:'Rotation2D (angle)',
1632:'Returnera matrisen för en rotation kring origo i R<superscript>2</superscript>.',
1634:'Rotation3DX (angle)',
1635:'Returnera matrisen för en rotation kring x-axeln genom origo i R<superscript>3</superscript>.',
1637:'Rotation3DY (angle)',
1638:'Returnera matrisen för en rotation kring y-axeln genom origo i R<superscript>3</superscript>.',
1640:'Rotation3DZ (angle)',
1641:'Returnera matrisen för en rotation kring z-axeln genom origo i R<superscript>3</superscript>.',
1644:'Hämta en basmatris för matrisens radrum.',
1647:'Beräkna (v,w) med avseende på den seskvilinjära form som definieras av matrisen A.',
1650:'Returnera en funktion som beräknar värdet för två vektorer med avseende på den seskvilinjära form som definieras av A.'}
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
technical={1626,1627,1629,1630,1633,1634,1636,1637,1639,1640,1642,1643,1645,1646,1648,1649}
notes={1628:'Rättade den oidiomatiska beskrivningen av Rossermatrisens användning som testproblem för symmetriska egenvärdesproblem.',1630:'Återställde det faktiska GEL-argumentet angle i funktionssignaturen; källans synopsis använder exakt den identifieraren.',1632:'Rättade den kantiga formuleringen till en naturlig beskrivning av rotationsmatrisen och bevarade R²-markupen.',1634:'Återställde det faktiska GEL-argumentet angle i funktionssignaturen.',1635:'Gjorde rotationsaxeln genom origo tydlig och bevarade R³-markupen.',1637:'Återställde det faktiska GEL-argumentet angle i funktionssignaturen.',1638:'Gjorde rotationsaxeln genom origo tydlig och bevarade R³-markupen.',1640:'Återställde det faktiska GEL-argumentet angle i funktionssignaturen.',1641:'Gjorde rotationsaxeln genom origo tydlig och bevarade R³-markupen.',1644:'Rättade den kantiga prepositionen till den naturliga formen ”matrisens radrum”.',1647:'Översatte kvarlämnat engelskt ”given by” till ”som definieras av” och bevarade den matematiska termen seskvilinjär form.',1650:'Översatte kvarlämnat engelskt ”given by” och förtydligade vad funktionen returnerar; den tekniska termen bevarades.'}
rows=[]
for i in range(1626,1651):
 e=active[i-1];o=e.msgstr;v=proposals.get(i,o);code=i in technical
 rows.append({'po_entry':i,'msgid':e.msgid,'current':o,'proposed':v,'changed':o!=v,'nontranslatable_code_example':code,'reviewed':True,'review_note':notes.get(i,'Länktext, beskrivande löptext, teknisk GEL-identifierare eller signatur; granskad i sammanhang och bevarad.')})
for name,data in [('row-review-part-66.json',rows),('reviewed-changes-part-66.json',rows),('review-changes-part-66.json',[r for r in rows if r['changed']])]:
 (base/name).write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'entries':len(rows),'changed':sum(r['changed'] for r in rows),'visible':len(rows)-len(technical),'technical':len(technical),'changed_identifiers':[r['po_entry'] for r in rows if r['changed'] and r['nontranslatable_code_example']]}))
