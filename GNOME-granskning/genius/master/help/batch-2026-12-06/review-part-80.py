import json,re
from pathlib import Path
import polib
base=Path(__file__).parent; g=base.parent; po_path=g/'genius.master.help.sv.reviewed.po'; baseline=base/'review-baseline-part-80.po'
if not baseline.exists(): baseline.write_bytes(po_path.read_bytes())
active=[e for e in polib.pofile(str(baseline)) if not e.obsolete]; assert len(active)==2466
proposals={
 1980:'Felfunktionen, 2/sqrt(pi) * int_0^x e^(-t^2) dt.',
 1984:'Fejérkärnan av ordning <varname>n</varname> beräknad för <varname>t</varname>',
 1989:'Gammafunktionen. För närvarande är den endast implementerad för reella värden.',
 1996:'Huvudgrenen av Lambert W-funktionen, beräknad endast för reella värden större än eller lika med <userinput>-1/e</userinput>. Det innebär att <function>LambertW</function> är inversen till uttrycket <userinput>x*e^x</userinput>. Även för reella <varname>x</varname> är detta uttryck inte injektivt och har därför två grenar över <userinput>[-1/e,0)</userinput>. Se <link linkend="gel-function-LambertWm1"><function>LambertWm1</function></link> för den andra reella grenen.',
 2000:'Grenen med index −1 av Lambert W-funktionen, beräknad endast för reella värden större än eller lika med <userinput>-1/e</userinput> och mindre än 0. Det innebär att <function>LambertWm1</function> är den andra grenen av inversen till <userinput>x*e^x</userinput>. Se <link linkend="gel-function-LambertW"><function>LambertW</function></link> för huvudgrenen.'
}
notes={
 1980:'Rättade ett matematiskt sakfel i nämnaren: källan anger sqrt(pi), inte sqrt(2).',
 1984:'Återställde den vedertagna stavningen Fejér och gjorde funktionsutvärderingen vid t tydlig; markup och variabelnamn bevaras.',
 1989:'Gjorde den elliptiska fortsättningen fullständig med ett tydligt pronomen.',
 1996:'Standardiserade namnet Lambert W-funktionen, bytte den oprecisa frasen ”1 till 1” mot den matematiska termen injektiv och bevarade intervall, uttryck och länkar.',
 2000:'Förtydligade grenen med index −1 och standardiserade namnet Lambert W-funktionen; gränsvärden, markup och GEL-identifierare bevaras.'
}
blocks=re.split(r'(\n\s*\n)',baseline.read_text(encoding='utf-8'));seen=set();pos=0
for bi,block in enumerate(blocks):
 if not block.strip(): continue
 try: one=polib.pofile(block)
 except Exception: continue
 if not one: continue
 e=one[0]
 if e.obsolete: continue
 pos+=1
 if pos not in proposals: continue
 m=re.search(r'(?m)^msgstr\s+"(?:[^"\\]|\\.)*"(?:\n"(?:[^"\\]|\\.)*")*',block); assert m,pos
 val=proposals[pos].replace('\\','\\\\').replace('"','\\"').replace('\n','\\n'); blocks[bi]=block[:m.start()]+'msgstr "'+val+'"'+block[m.end():];seen.add(pos)
assert seen==set(proposals),seen
po_path.write_text(''.join(blocks),encoding='utf-8')
reviewed=[e for e in polib.pofile(str(po_path)) if not e.obsolete]
technical={1977,1978,1982,1983,1986,1987,1991,1992,1994,1995,1998,1999};rows=[]
for i in range(1976,2001):
 o=active[i-1]; n=reviewed[i-1]
 rows.append({'po_entry':i,'msgid':o.msgid,'current':o.msgstr,'proposed':n.msgstr,'changed':o.msgstr!=n.msgstr,'nontranslatable_code_example':i in technical,'reviewed':True,'review_note':notes.get(i,'Granskad mot aktuell engelska post i den senaste sparade POT-filen. Svensk betydelse och DocBook-markup, länk, GEL-identifierare och teknisk form kontrollerades.')})
for name,data in [('row-review-part-80.json',rows),('reviewed-changes-part-80.json',rows),('review-changes-part-80.json',[r for r in rows if r['changed']])]: (base/name).write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'reviewed':len(rows),'semantic':sum(not r['nontranslatable_code_example'] for r in rows),'technical':sum(r['nontranslatable_code_example'] for r in rows),'changed':sum(r['changed'] for r in rows)},ensure_ascii=False))
