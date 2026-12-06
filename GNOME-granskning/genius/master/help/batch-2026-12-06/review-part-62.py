import json, re, polib
from pathlib import Path
base=Path(__file__).parent
g=base.parent
po=g/'genius.master.help.sv.reviewed.po'
pot=base/'live-check-011/genius-help.master.pot'
baseline=base/'review-baseline-part-62.po'
raw=po.read_text(encoding='utf-8')
baseline.write_text(raw,encoding='utf-8')
parsed=polib.pofile(str(po)); active=[e for e in parsed if not e.obsolete]
assert len(active)==2466
proposals={
1529:'Testa om en vektor tillhör ett underrum.',
1532:'Är en matris eller ett tal inverterbart? En heltalsmatris är inverterbar om och endast om den är inverterbar över heltalen.',
1535:'Är en matris eller ett tal inverterbart över en kropp.',
1538:'Är <varname>M</varname> en normalmatris, det vill säga gäller <userinput>M*M\' == M\'*M</userinput>?',
1542:'Är <varname>M</varname> en hermitesk matris som är positivt definit? Det innebär att värdet på <userinput>HermitianProduct(M*v,v)</userinput> alltid är strikt positivt för varje vektor <varname>v</varname>. <varname>M</varname> måste vara kvadratisk och hermitesk för att vara positivt definit. Funktionen kontrollerar att determinanten för varje principal delmatris är icke-negativ. (Se <link linkend="gel-function-HermitianProduct">HermitianProduct</link>)',
1543:'Observera att vissa författare (till exempel Mathworld) inte kräver att <varname>M</varname> är hermitesk. Då ställs villkoret på realdelen av den inre produkten, men vi använder inte den tolkningen. Om du vill utföra den kontrollen kan du kontrollera den hermiteska delen av matrisen <varname>M</varname> så här: <userinput>IsPositiveDefinite(M+M\')</userinput>.',
1547:'Är <varname>M</varname> en hermitesk matris som är positivt semidefinit? Det innebär att värdet på <userinput>HermitianProduct(M*v,v)</userinput> alltid är icke-negativt för varje vektor <varname>v</varname>. <varname>M</varname> måste vara kvadratisk och hermitesk för att vara positivt semidefinit. Funktionen kontrollerar att determinanten för varje principal delmatris är icke-negativ. (Se <link linkend="gel-function-HermitianProduct">HermitianProduct</link>)',
1548:'Observera att vissa författare inte kräver att <varname>M</varname> är hermitesk. Då ställs villkoret på realdelen av den inre produkten, men vi använder inte den tolkningen. Om du vill utföra den kontrollen kan du kontrollera den hermiteska delen av matrisen <varname>M</varname> så här: <userinput>IsPositiveSemidefinite(M+M\')</userinput>.',
}
# Replace only the msgstr payload in each matching PO entry, leaving all other source bytes intact.
def quote(s): return '"'+s.replace('\\','\\\\').replace('"','\\"').replace('\n','\\n')+'"'
blocks=re.split(r'(\n\s*\n)',raw); seen=set()
for bi,block in enumerate(blocks):
 if not block.strip(): continue
 try:
  pp=polib.pofile(block)
 except Exception: continue
 if not pp: continue
 e=pp[0]
 idx=next((i+1 for i,x in enumerate(active) if x.msgid==e.msgid and x.msgctxt==e.msgctxt),None)
 if idx not in proposals: continue
 old=e.msgstr; new=proposals[idx]
 assert old!=new,idx
 m=re.search(r'(?m)^msgstr\s+"(?:[^"\\]|\\.)*"(?:\n"(?:[^"\\]|\\.)*")*',block)
 assert m,(idx,block[:300])
 blocks[bi]=block[:m.start()]+('msgstr '+quote(new))+block[m.end():]
 seen.add(idx)
assert seen==set(proposals), (seen,set(proposals))
po.write_text(''.join(blocks),encoding='utf-8')
newpo=polib.pofile(str(po)); assert len([e for e in newpo if not e.obsolete])==2466
oldmap={(e.msgid,e.msgctxt):e for e in active}
rows=[]
for i in range(1526,1551):
 e=active[i-1]; old=oldmap[(e.msgid,e.msgctxt)]
 proposed=proposals.get(i,e.msgstr)
 code=(i in {1527,1528,1530,1531,1533,1534,1536,1537,1540,1541,1545,1546,1550})
 note={1529:'Valde den idiomatiska formuleringen ”tillhör ett underrum”; termträffen i GNOME-TM bekräftar samma användning.',1532:'Rättade meningen för idiomatisk svensk ordföljd och uttrycklig fråga; bevarade inverterbar och om och endast om.',1535:'Rättade kongruens genom att formulera frågan med gemensamt predikativ: ”en matris eller ett tal inverterbart”.',1538:'Gjorde förklaringen till en naturlig frågesats och skrev normalmatris som sammansättning; M och uttrycket bevaras.',1542:'Rättade adjektivens kongruens och den oidiomatiska konstruktionen; lade tillbaka varname-markeringen runt v och bevarade alla uttryck, länk-ID:n och formler.',1543:'Rättade sakfel i funktionsnamnet till IsPositiveDefinite enligt källan och förenklade den svenska förklaringen.',1547:'Rättade adjektivens kongruens och den oidiomatiska konstruktionen; lade tillbaka varname-markeringen runt v och bevarade alla uttryck och länkar.',1548:'Gjorde meningsbyggnaden idiomatisk och behöll exakt IsPositiveSemidefinite-uttrycket från källan.'}.get(i,'Teknisk GEL-funktionsidentifierare eller signatur; bevarad exakt.')
 rows.append({'po_entry':i,'msgid':e.msgid,'current':old.msgstr,'proposed':proposed,'changed':old.msgstr!=proposed,'nontranslatable_code_example':code,'reviewed':True,'review_note':note})
(base/'row-review-part-62.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
(base/'review-changes-part-62.json').write_text(json.dumps([r for r in rows if r['changed']],ensure_ascii=False,indent=2)+'\n')
(base/'reviewed-changes-part-62.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
