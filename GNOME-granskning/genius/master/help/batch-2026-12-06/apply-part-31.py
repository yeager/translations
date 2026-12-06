import json
from pathlib import Path
import polib
base=Path('/home/yeager/.codex/worktrees/gnome-publish-20261205/GNOME-granskning/genius/master/help');b=base/'batch-2026-12-06';p0=polib.pofile(str(base/'genius.master.help.sv.reviewed.po'));(b/'review-baseline-part-31.po').write_text(str(p0));p=polib.pofile(str(b/'review-baseline-part-31.po'))
tr={
755:'MixedFractions = booleskt värde',
756:'Om värdet är true (sant) skrivs blandade bråk ut.',
760:'Funktionen ska ta tre argument: själva funktionen samt de nedre och övre integrationsgränserna.',
761:'Som standard används <link linkend="gel-function-AdaptiveGaussKronrod"><function>AdaptiveGaussKronrod</function></link>, som implementerar en adaptiv algoritm baserad på Gauss–Kronrod-regeln G7 K15. Funktionen ska ta tre argument: själva funktionen samt de nedre och övre integrationsgränserna.',
762:'Från och med version 1.0.28 behöver funktionen inte längre det fjärde argumentet som anger antalet steg.',
765:'Standardantal steg för mittpunktsregeln, vänster- och högerrektangelreglerna, trapetsregeln och Simpsons sammansatta regel. Om någon av reglerna används som <link linkend="gel-function-NumericalIntegral"><function>NumericalIntegralFunction</function></link> används samma antal steg när <link linkend="gel-function-NumericalIntegral"><function>NumericalIntegral</function></link> anropas. Som standard används den adaptiva Gauss–Kronrod-metoden, som inte använder den här parametern.',
768:'När ett annat tal i objektet (en matris eller ett värde) som skrivs ut är större än 10<superscript>-OutputChopWhenExponent</superscript> och talet som ska skrivas ut är mindre än 10<superscript>-OutputChopExponent</superscript>, visas <computeroutput>0.0</computeroutput> i stället.',
769:'Utdata klipps aldrig om <function>OutputChopExponent</function> är noll. Värdet måste vara ett icke-negativt heltal.',
770:'Om utdata alltid ska klippas enligt <function>OutputChopExponent</function> ställer du in <function>OutputChopWhenExponent</function> på ett värde som är minst lika stort som <function>OutputChopExponent</function>.',
773:'Anger när utdata ska klippas. Se <link linkend="gel-function-OutputChopExponent"><function>OutputChopExponent</function></link>.'}
excluded={751,754,757,763,766,771,774};rows=[]
for i in range(751,776):
 e=p[i-1];cur=e.msgstr;new=tr.get(i,cur)
 if cur!=new:e.msgstr=new
 note=('GEL-ankare eller tekniskt parameternamn; lämnas exakt som i källan.' if i in excluded else ('Granskad. Det översättningsbara metavariabelnamnet har lokaliserats; funktionsnamn och syntax bevaras.' if i==755 else ('Rättad för betydelse och idiomatisk svenska; DocBook-markup och tekniska värden bevaras.' if cur!=new else 'Granskad mot aktuell källa och sammanhang; lämnas oförändrad.')))
 rows.append({'po_entry':i,'msgid':e.msgid,'current':cur,'proposed':new,'changed':cur!=new,'nontranslatable_code_example':i in excluded,'reviewed':True,'review_note':note})
assert len(rows)==25 and sum(r['changed'] for r in rows)==10
p.save(str(base/'genius.master.help.sv.reviewed.po'))
for name,data in [('row-review-part-31.json',rows),('review-changes-part-31.json',[{'po_entry':r['po_entry'],'msgid':r['msgid'],'current':r['current'],'proposed':r['proposed']} for r in rows if r['changed']]),('reviewed-changes-part-31.json',[{'po_entry':r['po_entry'],'msgid':r['msgid'],'translation':r['proposed'],'reason':r['review_note']} for r in rows if r['changed']])]: (b/name).write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'reviewed_rows':25,'user_visible_pairs_reviewed':25-len(excluded),'changed':sum(r['changed'] for r in rows),'unchanged_user_visible_entries':sum(not r['changed'] and not r['nontranslatable_code_example'] for r in rows),'technical_anchors_left_exact':len(excluded)},ensure_ascii=False))
