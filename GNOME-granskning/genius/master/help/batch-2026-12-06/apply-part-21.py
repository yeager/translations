import json
from pathlib import Path
import polib
base=Path('/home/yeager/.codex/worktrees/gnome-publish-20261205/GNOME-granskning/genius/master/help');b=base/'batch-2026-12-06';p=polib.pofile(str(b/'review-baseline-part-21.po'))
tr={
502:'Visa hjälp för en viss funktion genom att skriva följande i konsolen: <_:programlisting-1/>',
507:'Visa hjälp eller hjälp för en funktion eller ett kommando.',
510:'Läs in en fil i tolken. Filens innehåll körs som om det hade skrivits på kommandoraden.',
519:'Visa filerna i den aktuella katalogen.',
522:'Läs in en insticksmodul. En insticksmodul med det namnet måste vara installerad i rätt katalog på systemet.'
}
excluded={504,505,508,511,514,515,517,518,520,524};rows=[]
for i in range(501,526):
 e=p[i-1];cur=e.msgstr;new=tr.get(i,cur)
 if cur!=new:e.msgstr=new
 note=('Ren kommandosyntax eller funktionsidentifierare; jämförd med genius.xml och lämnad exakt oförändrad.' if i in excluded else ('Granskad. Svensk metavariabel bevaras; kommandoidentifierare och tekniska värden är oförändrade.' if i in {501,506,509,512,521,524,525} else ('Ändrad för tydligare och idiomatisk svenska; kommandonamn, DocBook-taggar och exempel bevaras.' if cur!=new else 'Granskad mot källan och i sitt sammanhang; lämnas oförändrad.')))
 rows.append({'po_entry':i,'msgid':e.msgid,'current':cur,'proposed':new,'changed':cur!=new,'nontranslatable_code_example':i in excluded,'reviewed':True,'review_note':note})
assert len(rows)==25 and all(r['msgid'] for r in rows)
p.save(str(base/'genius.master.help.sv.reviewed.po'))
for name,data in [('row-review-part-21.json',rows),('review-changes-part-21.json',[{'po_entry':r['po_entry'],'msgid':r['msgid'],'current':r['current'],'proposed':r['proposed']} for r in rows if r['changed']]),('reviewed-changes-part-21.json',[{'po_entry':r['po_entry'],'msgid':r['msgid'],'translation':r['proposed'],'reason':r['review_note']} for r in rows if r['changed']])]: (b/name).write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'reviewed_rows':25,'user_facing_pairs':15,'changed':sum(r['changed'] for r in rows),'unchanged_user_facing':sum(not r['changed'] and not r['nontranslatable_code_example'] for r in rows),'literal_code_entries':len(excluded)},ensure_ascii=False))
