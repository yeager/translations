import json,re
from pathlib import Path
import polib
base=Path(__file__).parent;g=base.parent;po_path=g/'genius.master.help.sv.reviewed.po';baseline=base/'review-baseline-part-78.po'
if not baseline.exists():baseline.write_bytes(po_path.read_bytes())
active=[e for e in polib.pofile(str(baseline)) if not e.obsolete];assert len(active)==2466
proposals={
 1927:'Beräkna den ensidiga derivatan med trepunktsformeln.',
 1930:'Returnera en funktion som är den periodiska utvidgningen av <function>f</function> från intervallet <userinput>[a,b]</userinput> och har perioden <userinput>b-a</userinput>.',
 1934:'Numerisk integration med högerrektangelregeln på intervallet [a,b], indelat i n delintervall.',
 1940:'Numerisk integration med trapetsregeln på intervallet [a,b], indelat i <varname>n</varname> delintervall.',
 1943:'Beräkna den tvåsidiga derivatan med fempunktsformeln.',
 1946:'Beräkna den tvåsidiga derivatan med trepunktsformeln.',
 1950:'Alternativa namn: <function>Arg</function> och <function>arg</function>'
}
notes={
 1927:'Rättade satsen med bestämd form och den etablerade termen fem-/trepunktsformel.',
 1930:'Gjorde meningen idiomatisk och knöt definitionen tydligare till intervallet för f; bevarade intervall- och perioduttrycken.',
 1934:'Rättade den särskrivna termen till högerrektangelregeln och formulerade metoden som numerisk integration.',
 1940:'Formulerade metoden som numerisk integration med trapetsregeln; behöll n som DocBook-markerad metavariabel.',
 1943:'Rättade satsen med bestämd form och etablerad term för fempunktsformeln.',
 1946:'Rättade satsen med bestämd form och etablerad term för trepunktsformeln.',
 1950:'Gjorde pluralrubriken idiomatisk och behöll båda funktionsaliasen.'
}
blocks=re.split(r'(\n\s*\n)',baseline.read_text(encoding='utf-8'));seen=set();pos=0
for bi,block in enumerate(blocks):
 if not block.strip():continue
 try:one=polib.pofile(block)
 except Exception:continue
 if not one:continue
 e=one[0]
 if e.obsolete:continue
 pos+=1
 if pos not in proposals:continue
 m=re.search(r'(?m)^msgstr\s+"(?:[^"\\]|\\.)*"(?:\n"(?:[^"\\]|\\.)*")*',block);assert m,pos
 val=proposals[pos].replace('\\','\\\\').replace('"','\\"').replace('\n','\\n');blocks[bi]=block[:m.start()]+'msgstr "'+val+'"'+block[m.end():];seen.add(pos)
assert seen==set(proposals);po_path.write_text(''.join(blocks),encoding='utf-8')
reviewed=[e for e in polib.pofile(str(po_path)) if not e.obsolete]
technical={1926,1928,1929,1932,1933,1935,1936,1938,1939,1941,1942,1944,1945,1948,1949}
rows=[]
for i in range(1926,1951):
 o=active[i-1];n=reviewed[i-1];rows.append({'po_entry':i,'msgid':o.msgid,'current':o.msgstr,'proposed':n.msgstr,'changed':o.msgstr!=n.msgstr,'nontranslatable_code_example':i in technical,'reviewed':True,'review_note':notes.get(i,'Granskad mot aktuell engelska källtext i C/genius.xml. DocBook-markup, länk, GEL-identifierare och teknisk form kontrollerades och bevarades.')})
for name,data in [('row-review-part-78.json',rows),('reviewed-changes-part-78.json',rows),('review-changes-part-78.json',[r for r in rows if r['changed']])]:
 (base/name).write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'reviewed':len(rows),'semantic':sum(not r['nontranslatable_code_example'] for r in rows),'technical':sum(r['nontranslatable_code_example'] for r in rows),'changed':sum(r['changed'] for r in rows)},ensure_ascii=False))
