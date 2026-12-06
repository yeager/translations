import json,re
from pathlib import Path
import polib
base=Path(__file__).parent;g=base.parent;po_path=g/'genius.master.help.sv.reviewed.po';baseline=base/'review-baseline-part-82.po'
if not baseline.exists():baseline.write_bytes(po_path.read_bytes())
active=[e for e in polib.pofile(str(baseline)) if not e.obsolete];assert len(active)==2466
proposals={
 2033:'Enhetsstegfunktionen är 0 för x&lt;0 och 1 annars. Funktionen är integralen av Diracs deltafunktion och kallas även Heavisidefunktionen.',
 2037:'Funktionen <function>cis</function> är identisk med uttrycket <userinput>cos(x)+1i*sin(x)</userinput>',
 2040:'Omvandla grader till radianer.',
 2043:'Omvandla radianer till grader.'
}
notes={
 2033:'Gjorde meningen fullständig, rättade prepositionen och sammansättningen deltafunktion samt ersatte den elliptiska fortsättningen med en idiomatisk formulering.',
 2037:'Gjorde relationen mellan funktionen och uttrycket tydlig och tog bort den felaktiga konstruktionen ”detta är samma sak som”.',
 2040:'Valde det idiomatiska svenska verbet omvandla för enhetsbyte.',
 2043:'Valde det idiomatiska svenska verbet omvandla för enhetsbyte.'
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
assert seen==set(proposals),seen
po_path.write_text(''.join(blocks),encoding='utf-8');new=[e for e in polib.pofile(str(po_path)) if not e.obsolete]
technical={2026,2027,2031,2032,2035,2036,2038,2039,2041,2042,2044,2045,2049,2050};rows=[]
for i in range(2026,2051):
 o=active[i-1];n=new[i-1];rows.append({'po_entry':i,'msgid':o.msgid,'current':o.msgstr,'proposed':n.msgstr,'changed':o.msgstr!=n.msgstr,'nontranslatable_code_example':i in technical,'reviewed':True,'review_note':notes.get(i,'Granskad mot aktuell engelska post i den senaste sparade POT-filen och källfilen genius.xml. DocBook-markup, länk, GEL-identifierare och teknisk form kontrollerades.')})
for name,data in [('row-review-part-82.json',rows),('reviewed-changes-part-82.json',rows),('review-changes-part-82.json',[r for r in rows if r['changed']])]: (base/name).write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'reviewed':len(rows),'semantic':sum(not r['nontranslatable_code_example'] for r in rows),'technical':sum(r['nontranslatable_code_example'] for r in rows),'changed':sum(r['changed'] for r in rows)},ensure_ascii=False))
