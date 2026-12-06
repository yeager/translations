import json
from pathlib import Path
import polib
base=Path('/home/yeager/.codex/worktrees/gnome-publish-20261205/GNOME-granskning/genius/master/help');b=base/'batch-2026-12-06';p=polib.pofile(str(b/'review-baseline-part-25.po'))
tr={602:'DisplayVariables (variabel1,variabel2,...)',606:'Om funktionen anropas utan argument (du måste ändå ange en tom argumentlista), som i <_:programlisting-1/>, skrivs alla variabler ut tillsammans med ett stackspår, ungefär som i den grafiska versionens <guilabel>Visa användarvariabler</guilabel>.',609:'error (sträng)',610:'Skriver ut en sträng till standardfelströmmen (konsolen).',621:'Visar användarhandboken.',623:'print (sträng)',624:'Skriver ut ett uttryck och avslutar med en radbrytning. Argumentet <varname>sträng</varname> kan vara vilket uttryck som helst. Innan uttrycket skrivs ut omvandlas det till en sträng.'}
excluded={601,603,605,608,611,612,615,616,619,620,622,625};rows=[]
for i in range(601,626):
 e=p[i-1];cur=e.msgstr;new=tr.get(i,cur)
 if cur!=new:e.msgstr=new
 note=('GEL-ankare, funktionsnamn eller körbart kodexempel; lämnas exakt som i källan.' if i in excluded else ('Granskad. Metavariabler har översatts; funktionsnamn och syntax bevaras.' if i in tr and i in {602,609,623} else ('Rättad för betydelse och idiomatisk svenska; DocBook-markup och tekniska värden bevaras.' if cur!=new else 'Granskad mot aktuell källa och sammanhang; lämnas oförändrad.')))
 rows.append({'po_entry':i,'msgid':e.msgid,'current':cur,'proposed':new,'changed':cur!=new,'nontranslatable_code_example':i in excluded,'reviewed':True,'review_note':note})
assert len(rows)==25;p.save(str(base/'genius.master.help.sv.reviewed.po'))
for name,data in [('row-review-part-25.json',rows),('review-changes-part-25.json',[{'po_entry':r['po_entry'],'msgid':r['msgid'],'current':r['current'],'proposed':r['proposed']} for r in rows if r['changed']]),('reviewed-changes-part-25.json',[{'po_entry':r['po_entry'],'msgid':r['msgid'],'translation':r['proposed'],'reason':r['review_note']} for r in rows if r['changed']])]: (b/name).write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'reviewed_rows':25,'user_facing_pairs':25-len(excluded),'changed':sum(r['changed'] for r in rows),'unchanged_user_facing':sum(not r['changed'] and not r['nontranslatable_code_example'] for r in rows),'protected_code_entries':len(excluded)},ensure_ascii=False))
