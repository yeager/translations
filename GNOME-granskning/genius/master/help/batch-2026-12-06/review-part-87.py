import json,re
from pathlib import Path
import polib
base=Path(__file__).parent;g=base.parent;po_path=g/'genius.master.help.sv.reviewed.po';baseline=base/'review-baseline-part-87.po'
if not baseline.exists():baseline.write_bytes(po_path.read_bytes())
active=[e for e in polib.pofile(str(baseline)) if not e.obsolete];assert len(active)==2466
proposals={
2151:'Beräkna standardavvikelsen för alla element i en hel matris.',
2157:'DividePoly (p,q,&rest)',
2158:'Dividera två polynom (representerade som vektorer) med lång division. Funktionen returnerar kvoten. Det valfria argumentet <varname>rest</varname> används för att returnera resten, som har lägre grad än <varname>q</varname>.',
2162:'Kontrollera om en vektor kan användas som polynom.',
2167:'NewtonsMethodPoly (polynom,gissning,epsilon,maxn)',
2168:'Hitta ett nollställe till ett polynom med Newtons metod. <varname>polynom</varname> är polynomet representerat som en vektor och <varname>gissning</varname> är startvärdet. Funktionen returnerar när skillnaden mellan två på varandra följande värden är mindre än <varname>epsilon</varname>, eller efter <varname>maxn</varname> försök. Om försöksgränsen nås returneras <constant>null</constant> för att ange misslyckande.',
2173:'Beräkna polynomets andraderivata (polynomet representerat som en vektor).'
}
notes={2151:'Gjorde det tydligt att standardavvikelsen beräknas av matrisens samtliga element.',2157:'Översatte metavariabeln r till rest i det valfria referensargumentet; p och q är matematiska variabelnamn.',2158:'Rättade pluralformen och returmeningen; översatte r-metavariabeln till rest och bevarade dess roll som utargument.',2162:'Rättade den oidiomatiska frasen ”användbar som ett polynom”.',2167:'Översatte metavariabeln poly till polynom och behöll den redan översatta gissning-variabeln.',2168:'Ersatte rot med nollställe, översatte poly-metavariabeln och skrev om felaktigt formulerat konvergens- och returvillkor.',2173:'Använde beräkna i stället för det felaktiga ta och förtydligade vektorrepresentationen.'}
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
technical={2153,2154,2156,2160,2161,2163,2164,2166,2170,2171,2172,2174,2175};rows=[]
for i in range(2151,2176):
 o=active[i-1];n=new[i-1];rows.append({'po_entry':i,'msgid':o.msgid,'current':o.msgstr,'proposed':n.msgstr,'changed':o.msgstr!=n.msgstr,'nontranslatable_code_example':i in technical,'reviewed':True,'review_note':notes.get(i,'Granskad mot aktuell engelska post och genius.xml från upstream-commit cd4f69c499c3e5714b6d01a23403fbf4df912747. Länkar, markup och GEL-identifierare kontrollerades.')})
for name,data in [('row-review-part-87.json',rows),('reviewed-changes-part-87.json',rows),('review-changes-part-87.json',[r for r in rows if r['changed']])]: (base/name).write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'reviewed':len(rows),'semantic':sum(not r['nontranslatable_code_example'] for r in rows),'technical':sum(r['nontranslatable_code_example'] for r in rows),'changed':sum(r['changed'] for r in rows)},ensure_ascii=False))
