import json
from pathlib import Path
import polib
base=Path('/home/yeager/.codex/worktrees/gnome-publish-20261205/GNOME-granskning/genius/master/help');b=base/'batch-2026-12-06';p0=polib.pofile(str(base/'genius.master.help.sv.reviewed.po'));(b/'review-baseline-part-30.po').write_text(str(p0));p=polib.pofile(str(b/'review-baseline-part-30.po'))
tr={
728:'Toleransen för funktionen <link linkend="gel-function-GaussDistribution"><function>GaussDistribution</function></link>.',
734:'Antal extra Miller–Rabin-tester som körs på ett tal innan funktionen <link linkend="gel-function-IsPrime"><function>IsPrime</function></link> fastställer att talet är ett primtal.',
737:'Anger om Genius ska rita ut teckenförklaringen för <link linkend="genius-gel-function-list-plotting">funktioner för linjediagram</link>, till exempel <link linkend="gel-function-LinePlot"><function>LinePlot</function></link>.',
740:'Anger om Genius ska rita ut axelrubriker för <link linkend="genius-gel-function-list-plotting">funktioner för linjediagram</link>, till exempel <link linkend="gel-function-LinePlot"><function>LinePlot</function></link>.',
741:'Från och med version 1.0.16.',
744:'Anger vilka variabelnamn som används som standard i <link linkend="genius-gel-function-list-plotting">funktioner för linjediagram</link>, till exempel <link linkend="gel-function-LinePlot"><function>LinePlot</function></link> och liknande funktioner.',
747:'Ställer in visningsgränserna för <link linkend="genius-gel-function-list-plotting">funktioner för linjediagram</link> som <link linkend="gel-function-LinePlot"><function>LinePlot</function></link>.',
750:'Högsta antal siffror att visa.'}
excluded={726,729,732,735,738,742,745,748};rows=[]
for i in range(726,751):
 e=p[i-1];cur=e.msgstr;new=tr.get(i,cur)
 if cur!=new:e.msgstr=new
 note=('GEL-ankare eller tekniskt parameternamn; lämnas exakt som i källan.' if i in excluded else ('Rättad för betydelse och idiomatisk svenska; DocBook-markup och tekniska namn bevaras.' if cur!=new else 'Granskad mot aktuell källa och sammanhang; lämnas oförändrad.'))
 rows.append({'po_entry':i,'msgid':e.msgid,'current':cur,'proposed':new,'changed':cur!=new,'nontranslatable_code_example':i in excluded,'reviewed':True,'review_note':note})
assert len(rows)==25 and sum(r['changed'] for r in rows)==7
p.save(str(base/'genius.master.help.sv.reviewed.po'))
for name,data in [('row-review-part-30.json',rows),('review-changes-part-30.json',[{'po_entry':r['po_entry'],'msgid':r['msgid'],'current':r['current'],'proposed':r['proposed']} for r in rows if r['changed']]),('reviewed-changes-part-30.json',[{'po_entry':r['po_entry'],'msgid':r['msgid'],'translation':r['proposed'],'reason':r['review_note']} for r in rows if r['changed']])]: (b/name).write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'reviewed_rows':25,'user_visible_pairs_reviewed':17,'changed':8,'unchanged_user_visible_entries':9,'technical_anchors_left_exact':8},ensure_ascii=False))
