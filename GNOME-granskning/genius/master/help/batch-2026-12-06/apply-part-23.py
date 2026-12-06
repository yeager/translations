import json
from pathlib import Path
import polib
base=Path('/home/yeager/.codex/worktrees/gnome-publish-20261205/GNOME-granskning/genius/master/help');b=base/'batch-2026-12-06';p=polib.pofile(str(b/'review-baseline-part-23.po'))
tr={
551:'Skapa ett heltal (0 för <constant>false</constant> eller 1 för <constant>true</constant>) från ett booleskt värde. <varname>booleskt värde</varname> kan också vara ett tal. I så fall tolkas ett värde som inte är noll som <constant>true</constant>, och noll som <constant>false</constant>.',
553:'IsBoolean (argument)',
556:'IsDefined (identifierare)',
557:'Kontrollera om en identifierare är definierad. Du kan ange en sträng eller en identifierare. Om du anger en matris utvärderas varje element för sig, och matrisen bör innehålla strängar eller identifierare.',
559:'IsFunction (argument)',
562:'IsFunctionOrIdentifier (argument)',
565:'IsFunctionRef (argument)',
568:'IsMatrix (argument)',
569:'Kontrollera om argumentet är en matris. Även om <constant>null</constant> ibland betraktas som en tom matris klassar funktionen <function>IsMatrix</function> inte <constant>null</constant> som en matris.',
571:'IsNull (argument)',
572:'Kontrollera om argumentet är värdet <constant>null</constant>.',
574:'IsString (argument)'
}
excluded={552,555,558,561,564,567,570,573};rows=[]
for i in range(551,576):
 e=p[i-1];cur=e.msgstr;new=tr.get(i,cur)
 if cur!=new:e.msgstr=new
 note=('GEL-funktionsidentifierare; jämfört med genius.xml och lämnat oförändrat.' if i in excluded else ('Översättningsbar metavariabel har översatts; funktionsidentifierare och konstantnamn bevaras.' if i in {553,556,559,562,565,568,571,574} else ('Ändrad för tydligare och korrekt svenska; DocBook-markup och GEL-identifierare bevaras.' if cur!=new else 'Granskad mot källan och i sitt sammanhang; lämnas oförändrad.')))
 rows.append({'po_entry':i,'msgid':e.msgid,'current':cur,'proposed':new,'changed':cur!=new,'nontranslatable_code_example':i in excluded,'reviewed':True,'review_note':note})
assert len(rows)==25
p.save(str(base/'genius.master.help.sv.reviewed.po'))
for name,data in [('row-review-part-23.json',rows),('review-changes-part-23.json',[{'po_entry':r['po_entry'],'msgid':r['msgid'],'current':r['current'],'proposed':r['proposed']} for r in rows if r['changed']]),('reviewed-changes-part-23.json',[{'po_entry':r['po_entry'],'msgid':r['msgid'],'translation':r['proposed'],'reason':r['review_note']} for r in rows if r['changed']])]: (b/name).write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'reviewed_rows':25,'user_facing_pairs':17,'changed':sum(r['changed'] for r in rows),'unchanged_user_facing':sum(not r['changed'] and not r['nontranslatable_code_example'] for r in rows),'literal_code_entries':len(excluded)},ensure_ascii=False))
