import json
from pathlib import Path
import polib
base=Path('/home/yeager/.codex/worktrees/gnome-publish-20261205/GNOME-granskning/genius/master/help')
b=base/'batch-2026-12-06'
p=polib.pofile(str(base/'genius.master.help.sv.reviewed.po'))
translations={
276:'Mindre än-operatorn. Returnerar <constant>true</constant> om <varname>a</varname> är mindre än <varname>b</varname>, annars <constant>false</constant>. Villkoret kan kedjas enligt exemplet <userinput>a &lt; b &lt; c</userinput> (operatorn kan också kombineras med operatorn för mindre än eller lika med).',
278:'Större än-operatorn. Returnerar <constant>true</constant> om <varname>a</varname> är större än <varname>b</varname>, annars <constant>false</constant>. Villkoret kan kedjas enligt exemplet <userinput>a &gt; b &gt; c</userinput> (operatorn kan också kombineras med operatorn för större än eller lika med).',
280:'Jämförelseoperatorn. Returnerar 0 om <varname>a</varname> är lika med <varname>b</varname>, -1 om <varname>a</varname> är mindre än <varname>b</varname> och 1 om <varname>a</varname> är större än <varname>b</varname>.',
282:'Logiskt och. Returnerar true om både <varname>a</varname> och <varname>b</varname> är true, annars false. När argumenten är tal räknas tal som inte är noll som true.',
284:'Logiskt eller. Returnerar true om antingen <varname>a</varname> eller <varname>b</varname> är true, annars false. När argumenten är tal räknas tal som inte är noll som true.',
286:'Logiskt exklusivt eller. Returnerar true om exakt ett av <varname>a</varname> och <varname>b</varname> är true, annars false. När argumenten är tal räknas tal som inte är noll som true.',
288:'Logiskt inte. Returnerar den logiska negationen av <varname>a</varname>.',
290:'Negationsoperatorn. Returnerar det negativa värdet av ett tal eller en matris (för en matris tillämpas operatorn elementvis).',
296:'Konjugattransponatet av en matris. Rader och kolumner byter plats, och varje element ersätts med sitt komplexkonjugat. Om elementet i rad i och kolumn j i <varname>a</varname> är x+iy, är elementet i rad j och kolumn i i <userinput>a\'</userinput> x-iy.',
298:'Matrisen transponeras utan att elementen konjugeras. Det innebär att elementet i rad i och kolumn j i <varname>a</varname> blir elementet i rad j och kolumn i i <userinput>a.\'</userinput>.',
300:'Hämta elementet på rad <varname>b</varname> och kolumn <varname>c</varname> i en matris. Om <varname>b</varname> och <varname>c</varname> är vektorer hämtas motsvarande rader, kolumner eller delmatriser.'
}
code={277,279,281,283,285,287,289,291,293,295,297,299}
rows=[]
for i in range(276,301):
 e=p[i-1];cur=e.msgstr;proposed=translations.get(i,cur)
 if cur!=proposed:e.msgstr=proposed
 rows.append({'po_entry':i,'msgid':e.msgid,'current':cur,'proposed':proposed,'changed':cur!=proposed,'nontranslatable_code_example':i in code,'reviewed':True,'review_note':('GEL-kodexemplet jämfördes med källan och lämnades exakt oförändrat.' if i in code else ('Beskrivningen rättades efter kontroll mot källtexten och Genius-terminologin; markup, identifierare och operatorsemantik bevaras.' if cur!=proposed else 'Granskad i sammanhanget; terminologi och betydelse är godtagbara och texten lämnas oförändrad.'))})
assert len(rows)==25 and sum(x['changed'] for x in rows)==11
p.save(str(base/'genius.master.help.sv.reviewed.po'))
(b/'row-review-part-12.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
(b/'review-changes-part-12.json').write_text(json.dumps([{'po_entry':x['po_entry'],'msgid':x['msgid'],'current':x['current'],'proposed':x['proposed']} for x in rows if x['changed']],ensure_ascii=False,indent=2)+'\n')
(b/'reviewed-changes-part-12.json').write_text(json.dumps([{'po_entry':x['po_entry'],'msgid':x['msgid'],'translation':x['proposed'],'reason':x['review_note']} for x in rows if x['changed']],ensure_ascii=False,indent=2)+'\n')
print('reviewed',len(rows),'semantic',sum(not x['nontranslatable_code_example'] for x in rows),'changed',sum(x['changed'] for x in rows),'code',sum(x['nontranslatable_code_example'] for x in rows))
