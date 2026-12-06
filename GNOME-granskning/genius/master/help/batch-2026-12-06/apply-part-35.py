import json
from pathlib import Path
import polib
base=Path('/home/yeager/.codex/worktrees/gnome-publish-20261205/GNOME-granskning/genius/master/help');b=base/'batch-2026-12-06';p0=polib.pofile(str(base/'genius.master.help.sv.reviewed.po'));(b/'review-baseline-part-35.po').write_text(str(p0));p=polib.pofile(str(b/'review-baseline-part-35.po'))
tr={
870:'Kontrollera om argumentet är ett komplext (icke-reellt) tal. Här avses uttryckligen ett icke-reellt tal: <userinput>IsComplex(3)</userinput> ger false (falskt), medan <userinput>IsComplex(3-1i)</userinput> ger true (sant).',
873:'Kontrollera om argumentet är ett rationellt tal, eventuellt komplext. Det innebär att både realdelen och, om talet är komplext, imaginärdelen anges som rationella tal. Med rationellt menas här att talet inte lagras som ett flyttal.'}
excluded={852,853,856,857,860,861,865,866,868,869,871,872,874,875};rows=[]
for i in range(851,876):
 e=p[i-1];cur=e.msgstr;new=tr.get(i,cur)
 if cur!=new:e.msgstr=new
 note=('GEL-funktionsnamn eller -signatur med argumentvariabel; teknisk syntax lämnas oförändrad.' if i in excluded else ('Källans exempel använder Re(3+4i) för imaginärdelen, trots att Re ger 3; källkodsexemplet har bevarats exakt och dokumenteras som ett sannolikt upstream-fel.' if i==863 else ('Rättad för idiomatisk svenska och tydlighet; exempelkod och booleska identifierare bevaras med svensk förklaring.' if cur!=new else 'Granskad mot aktuell källa och sammanhang; lämnas oförändrad.')))
 rows.append({'po_entry':i,'msgid':e.msgid,'current':cur,'proposed':new,'changed':cur!=new,'nontranslatable_code_example':i in excluded,'reviewed':True,'review_note':note})
assert len(rows)==25 and sum(r['changed'] for r in rows)==2
p.save(str(base/'genius.master.help.sv.reviewed.po'))
for name,data in [('row-review-part-35.json',rows),('review-changes-part-35.json',[{'po_entry':r['po_entry'],'msgid':r['msgid'],'current':r['current'],'proposed':r['proposed']} for r in rows if r['changed']]),('reviewed-changes-part-35.json',[{'po_entry':r['po_entry'],'msgid':r['msgid'],'translation':r['proposed'],'reason':r['review_note']} for r in rows if r['changed']])]: (b/name).write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'reviewed_rows':25,'user_visible_pairs_reviewed':11,'changed':2,'unchanged_user_visible_entries':9,'identifiers_and_signatures_left_exact':14},ensure_ascii=False))
