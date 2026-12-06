import json
from pathlib import Path
import polib
base=Path('/home/yeager/.codex/worktrees/gnome-publish-20261205/GNOME-granskning/genius/master/help');b=base/'batch-2026-12-06';p0=polib.pofile(str(base/'genius.master.help.sv.reviewed.po'));(b/'review-baseline-part-29.po').write_text(str(p0));p=polib.pofile(str(b/'review-baseline-part-29.po'))
tr={
701:'Antal iterationer som ska göras vid beräkning av kontinuitet och gränsvärden.',
704:'Antal steg i följd som måste ligga inom toleransen vid beräkning av kontinuitet.',
707:'Tolerans vid beräkning av funktioners kontinuitet och gränsvärden.',
710:'Antal iterationer som ska göras för att hitta gränsvärdet för derivatan.',
713:'Antal steg i följd som måste ligga inom toleransen vid beräkning av derivatan.',
716:'Tolerans vid beräkning av funktioners derivator.',
724:'FullExpressions = booleskt värde',
725:'Skriv ut fullständiga uttryck, även när de sträcker sig över flera rader.'}
excluded={702,705,708,711,714,717,720,723};rows=[]
for i in range(701,726):
 e=p[i-1];cur=e.msgstr;new=tr.get(i,cur)
 if cur!=new:e.msgstr=new
 note=('GEL-ankare eller tekniskt parameternamn; lämnas exakt som i källan.' if i in excluded else ('Granskad. Det översättningsbara metavariabelnamnet har lokaliserats; parameternamn och syntax bevaras.' if i==724 else ('Rättad för betydelse och idiomatisk svenska; DocBook-markup och tekniska namn bevaras.' if cur!=new else 'Granskad mot aktuell källa och sammanhang; lämnas oförändrad.')))
 rows.append({'po_entry':i,'msgid':e.msgid,'current':cur,'proposed':new,'changed':cur!=new,'nontranslatable_code_example':i in excluded,'reviewed':True,'review_note':note})
assert len(rows)==25 and sum(r['changed'] for r in rows)==8
p.save(str(base/'genius.master.help.sv.reviewed.po'))
for name,data in [('row-review-part-29.json',rows),('review-changes-part-29.json',[{'po_entry':r['po_entry'],'msgid':r['msgid'],'current':r['current'],'proposed':r['proposed']} for r in rows if r['changed']]),('reviewed-changes-part-29.json',[{'po_entry':r['po_entry'],'msgid':r['msgid'],'translation':r['proposed'],'reason':r['review_note']} for r in rows if r['changed']])]: (b/name).write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'reviewed_rows':25,'user_visible_pairs_reviewed':17,'changed':8,'unchanged_user_visible_entries':9,'technical_anchors_left_exact':8},ensure_ascii=False))
