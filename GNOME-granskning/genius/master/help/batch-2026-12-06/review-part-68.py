import json,re,polib
from pathlib import Path
base=Path(__file__).parent;g=base.parent;po=g/'genius.master.help.sv.reviewed.po';baseline=base/'review-baseline-part-68.po';baseline.write_text(po.read_text(encoding='utf-8'),encoding='utf-8')
parsed=polib.pofile(str(po));active=[e for e in parsed if not e.obsolete];assert len(active)==2466
proposals={
1681:'Vinkeln mellan två vektorer med avseende på den inre produkt som definieras av <varname>B</varname>. Om <varname>B</varname> inte anges används den vanliga hermiteska produkten. <varname>B</varname> kan antingen vara en seskvilinjär funktion med två argument eller en matris som definierar en seskvilinjär form.',
1687:'Snittet av underrummen som anges av M och N.',
1690:'Summan av vektorrummen M och N, det vill säga mängden {w | w = m + n, m ∈ M, n ∈ N}.',
1694:'Hämta den klassiska adjunkten (transponatet av kofaktormatrisen) till en matris.',
1698:'Beräkna den kolonnreducerade trappstegsformen.'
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
technical={1679,1680,1682,1683,1685,1686,1688,1689,1691,1692,1695,1696,1699,1700}
notes={1681:'Rättade ”vinkeln av” och det kvarlämnade ”given by”; formella B-parametern i <varname> bevarades exakt.',1687:'Rättade den oidiomatiska passiva konstruktionen till en tydlig beskrivning av snittet.',1690:'Översatte medlemskapsorden i matematiknotationen till standardtecknet ∈ och lade till ordet ”mängden” för läsbarhet; variabelnamnen bevarades.',1694:'Rättade prepositionen till ”adjunkten till en matris”. KTH:s svenska kursmaterial använder termen adjunkt; parentesen förklarar kofaktormatrisen.',1698:'Bytte ”kolumn-” till ”kolonn-” enligt Genius-termen kolonnrum och etablerad terminologi.'}
rows=[]
for i in range(1676,1701):
 e=active[i-1];o=e.msgstr;v=proposals.get(i,o)
 rows.append({'po_entry':i,'msgid':e.msgid,'current':o,'proposed':v,'changed':o!=v,'nontranslatable_code_example':i in technical,'reviewed':True,'review_note':notes.get(i,'Länktext, alias, GEL-funktionsnamn, argument eller matematisk symbol kontrollerades mot aktuell källtext och bevarades.')})
for name,data in [('row-review-part-68.json',rows),('reviewed-changes-part-68.json',rows),('review-changes-part-68.json',[r for r in rows if r['changed']])]:
 (base/name).write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'entries':len(rows),'changed':sum(r['changed'] for r in rows),'visible':sum(not r['nontranslatable_code_example'] for r in rows),'technical':len(technical)}))
