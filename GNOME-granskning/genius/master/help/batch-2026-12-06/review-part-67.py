import json,re,polib
from pathlib import Path
base=Path(__file__).parent;g=base.parent;po=g/'genius.master.help.sv.reviewed.po';baseline=base/'review-baseline-part-67.po';baseline.write_text(po.read_text(encoding='utf-8'),encoding='utf-8')
parsed=polib.pofile(str(po));active=[e for e in parsed if not e.obsolete];assert len(active)==2466
proposals={
1653:'Returnerar Smiths normalform för en matris över en kropp (resultatet får ettor på diagonalen).',
1657:'Returnerar Smiths normalform för kvadratiska heltalsmatriser.',
1659:'SolveLinearSystem (M,V,argument...)',
1660:'Lös det linjära systemet Mx=V. Returnera lösningen om den är entydig, annars <constant>null</constant>. De två extra referensparametrarna kan användas för att få de reducerade versionerna av M och V.',
1662:'ToeplitzMatrix (c, r...)',
1663:'Returnera Toeplitzmatrisen som bildas av den första kolumnen c och, valfritt, den första raden r. Om bara kolumnen c anges konjugeras den, och den okonjugerade versionen används som första rad, vilket ger en hermitesk matris (om det första elementet är reellt).',
1668:'Beräkna matrisens spår, det vill säga summan av diagonalelementen.',
1672:"Transponat av en matris. Detta är samma sak som operatorn <userinput>.'</userinput>."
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
technical={1651,1652,1655,1656,1658,1659,1661,1662,1665,1666,1670,1671,1674,1675}
notes={1653:'Förtydligade utfallet Smiths normalform över en kropp; bytte den oidiomatiska tidsfrasen mot ”resultatet får ettor på diagonalen”.',1657:'Tog bort den överflödiga upprepningen ”heltalsmatriser över heltal”; källkodens hjälprad anger att indata ska vara kvadratiska heltalsmatriser.',1659:'Översatte den generiska variadiska metavariabeln args till argument; den används som beskrivande signaturtext, inte som en namngiven GEL-identifierare.',1660:'Skilde lösningsvektorn från högerledet V och beskrev referensparametrarna enligt implementationen i funclib.c.',1662:'Återställde den faktiska formella GEL-parametern c; implementationen och beskrivningen använder c som första kolumn.',1663:'Återställde c enligt implementeringen och förbättrade formuleringarna om konjugering och den hermiteska matrisen.',1668:'Gjorde förklaringen av matrisens spår idiomatisk och mer direkt.',1672:'Rättade ”det samma” till naturliga ”samma sak” och bevarade operator-markupen.'}
rows=[]
for i in range(1651,1676):
 e=active[i-1];o=e.msgstr;v=proposals.get(i,o)
 rows.append({'po_entry':i,'msgid':e.msgid,'current':o,'proposed':v,'changed':o!=v,'nontranslatable_code_example':i in technical,'reviewed':True,'review_note':notes.get(i,'Funktionsnamn, argument, alias, länk eller matematisk symbol kontrollerades mot källkoden och bevarades.')})
for name,data in [('row-review-part-67.json',rows),('reviewed-changes-part-67.json',rows),('review-changes-part-67.json',[r for r in rows if r['changed']])]:
 (base/name).write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'entries':len(rows),'changed':sum(r['changed'] for r in rows),'visible':sum(not r['nontranslatable_code_example'] for r in rows),'technical':len(technical)}))
