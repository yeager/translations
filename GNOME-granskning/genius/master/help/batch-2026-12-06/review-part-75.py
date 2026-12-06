import json, re
from pathlib import Path
import polib
base=Path(__file__).parent
g=base.parent
po_path=g/'genius.master.help.sv.reviewed.po'
baseline=base/'review-baseline-part-75.po'
if not baseline.exists(): baseline.write_bytes(po_path.read_bytes())
active=[e for e in polib.pofile(str(baseline)) if not e.obsolete]
assert len(active)==2466
proposals={
 1851:'InfiniteProduct (func,start,inc)',
 1854:'InfiniteProduct2 (func,arg,start,inc)',
 1855:'Försök beräkna en oändlig produkt för en funktion med två parametrar, func(arg,n).',
 1857:'InfiniteSum (func,start,inc)',
 1860:'InfiniteSum2 (func,arg,start,inc)',
 1861:'Försök beräkna en oändlig summa för en funktion med två parametrar, func(arg,n).',
 1864:'Kontrollera om en reellvärd funktion är kontinuerlig vid x0 genom att beräkna gränsvärdet.',
 1867:'Kontrollera om funktionen är deriverbar genom att approximera vänster- och högergränsvärdena och jämföra dem.',
 1870:'Integrera med vänsterrektangelregeln på intervallet [a,b] med n delintervall.'
}
notes={
 1851:'Återställde GEL-signaturens argumentnamn exakt enligt den engelska synopsisraden. De är tekniska namn, inte löptext.',
 1854:'Återställde GEL-signaturens argumentnamn exakt enligt den engelska synopsisraden. De är tekniska namn, inte löptext.',
 1855:'Ersatte den oidiomatiska formuleringen ”dubbel parameter” med ”två parametrar” och bevarade anropsformen func(arg,n).',
 1857:'Återställde GEL-signaturens argumentnamn exakt enligt den engelska synopsisraden. De är tekniska namn, inte löptext.',
 1860:'Återställde GEL-signaturens argumentnamn exakt enligt den engelska synopsisraden. De är tekniska namn, inte löptext.',
 1861:'Ersatte den oidiomatiska formuleringen ”dubbel parameter” med ”två parametrar” och bevarade anropsformen func(arg,n).',
 1864:'Tog bort redundant ”där”; platsen x0 framgår redan av satsen och gränsvärdesberäkningen.',
 1867:'Gjorde formuleringen idiomatisk och tydliggjorde vad som jämförs utan att ändra metoden.',
 1870:'Rättade svensk terminologi och syntax för numerisk integrering med rektangelmetodens vänsterapproximation.'
}
technical={1853,1856,1859,1862,1863,1865,1866,1868,1869,1871,1872,1874,1875}
blocks=re.split(r'(\n\s*\n)',baseline.read_text(encoding='utf-8'))
seen=set();pos=0
for bi,block in enumerate(blocks):
 if not block.strip(): continue
 try: one=polib.pofile(block)
 except Exception: continue
 if not one: continue
 e=one[0]
 if e.obsolete: continue
 pos+=1
 if pos not in proposals: continue
 m=re.search(r'(?m)^msgstr\s+"(?:[^"\\]|\\.)*"(?:\n"(?:[^"\\]|\\.)*")*',block)
 assert m,pos
 val=proposals[pos].replace('\\','\\\\').replace('"','\\"').replace('\n','\\n')
 blocks[bi]=block[:m.start()]+'msgstr "'+val+'"'+block[m.end():]
 seen.add(pos)
assert seen==set(proposals),(seen,set(proposals))
po_path.write_text(''.join(blocks),encoding='utf-8')
reviewed=[e for e in polib.pofile(str(po_path)) if not e.obsolete]
rows=[]
for i in range(1851,1876):
 old=active[i-1];new=reviewed[i-1]
 rows.append({'po_entry':i,'msgid':old.msgid,'current':old.msgstr,'proposed':new.msgstr,'changed':old.msgstr!=new.msgstr,'nontranslatable_code_example':i in technical,'reviewed':True,'review_note':notes.get(i,'Källans DocBook-markup, länk, GEL-identifierare och teknisk form kontrollerades och bevarades.')})
for name,data in [('row-review-part-75.json',rows),('reviewed-changes-part-75.json',rows),('review-changes-part-75.json',[r for r in rows if r['changed']])]:
 (base/name).write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'reviewed':len(rows),'semantic':len(rows)-len(technical),'technical':len(technical),'changed':sum(r['changed'] for r in rows)},ensure_ascii=False))
