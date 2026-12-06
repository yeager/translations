import json,re
from pathlib import Path
import polib
base=Path(__file__).parent; g=base.parent; po_path=g/'genius.master.help.sv.reviewed.po'; baseline=base/'review-baseline-part-81.po'
if not baseline.exists(): baseline.write_bytes(po_path.read_bytes())
active=[e for e in polib.pofile(str(baseline)) if not e.obsolete]; assert len(active)==2466
proposals={
 2002:'MinimizeFunction (funktion,x,steg)',
 2003:'Hitta det första x-värdet där f(x)=0.',
 2006:'Möbiusavbildning av enhetsdisken på sig själv, där a avbildas på 0.',
 2010:'Möbiusavbildning med dubbelförhållandet som avbildar z2, z3 och z4 på 1, 0 respektive oändligheten.',
 2013:'Möbiusavbildning med dubbelförhållandet som avbildar oändligheten på oändligheten och z2, z3 på 1 respektive 0.',
 2016:'Möbiusavbildning med dubbelförhållandet som avbildar oändligheten på 1 och z3, z4 på 0 respektive oändligheten.',
 2019:'Möbiusavbildning med dubbelförhållandet som avbildar oändligheten på 0 och z2, z4 på 1 respektive oändligheten.',
 2022:'Poissonkärnan på D(0,1), inte normaliserad till 1; integralen av kärnan är 2pi.',
 2025:'Poissonkärnan på D(0,R), utan normalisering till 1.'
}
notes={
 2002:'Översatte de beskrivande metavariablerna func och incr till funktion och steg; x är en matematisk variabel och behålls.',
 2003:'Gjorde det underförstådda x-värdet tydligt i beskrivningen av nollstället.',
 2006:'Specificerade enhetsdisken och gjorde avbildningsrelationen tydlig.',
 2010:'Tog bort den dubbla som-konstruktionen och uttryckte punktavbildningarna direkt.',
 2013:'Tog bort den dubbla som-konstruktionen och uttryckte punktavbildningarna direkt.',
 2016:'Tog bort den dubbla som-konstruktionen och uttryckte punktavbildningarna direkt.',
 2019:'Tog bort den dubbla som-konstruktionen och uttryckte punktavbildningarna direkt.',
 2022:'Förtydligade att det är kärnans integral som har värdet 2pi; matematisk notation bevaras.',
 2025:'Gjorde nominalbeskrivningen idiomatisk utan att ändra normaliseringsvillkoret.'
}
blocks=re.split(r'(\n\s*\n)',baseline.read_text(encoding='utf-8'));seen=set();pos=0
for bi,block in enumerate(blocks):
 if not block.strip():continue
 try: one=polib.pofile(block)
 except Exception:continue
 if not one:continue
 e=one[0]
 if e.obsolete:continue
 pos+=1
 if pos not in proposals:continue
 m=re.search(r'(?m)^msgstr\s+"(?:[^"\\]|\\.)*"(?:\n"(?:[^"\\]|\\.)*")*',block);assert m,pos
 val=proposals[pos].replace('\\','\\\\').replace('"','\\"').replace('\n','\\n');blocks[bi]=block[:m.start()]+'msgstr "'+val+'"'+block[m.end():];seen.add(pos)
assert seen==set(proposals),seen
po_path.write_text(''.join(blocks),encoding='utf-8')
reviewed=[e for e in polib.pofile(str(po_path)) if not e.obsolete]
technical={2001,2004,2005,2008,2009,2011,2012,2014,2015,2017,2018,2020,2021,2023,2024};rows=[]
for i in range(2001,2026):
 o=active[i-1];n=reviewed[i-1]
 rows.append({'po_entry':i,'msgid':o.msgid,'current':o.msgstr,'proposed':n.msgstr,'changed':o.msgstr!=n.msgstr,'nontranslatable_code_example':i in technical,'reviewed':True,'review_note':notes.get(i,'Granskad mot aktuell engelska post i den senaste sparade POT-filen och källfilen genius.xml. DocBook-markup, länk, GEL-identifierare och teknisk form kontrollerades.')})
for name,data in [('row-review-part-81.json',rows),('reviewed-changes-part-81.json',rows),('review-changes-part-81.json',[r for r in rows if r['changed']])]: (base/name).write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'reviewed':len(rows),'semantic':sum(not r['nontranslatable_code_example'] for r in rows),'technical':sum(r['nontranslatable_code_example'] for r in rows),'changed':sum(r['changed'] for r in rows)},ensure_ascii=False))
