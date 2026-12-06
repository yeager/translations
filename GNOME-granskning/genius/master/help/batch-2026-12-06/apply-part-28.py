import json
from pathlib import Path
import polib
base=Path('/home/yeager/.codex/worktrees/gnome-publish-20261205/GNOME-granskning/genius/master/help')
b=base/'batch-2026-12-06'
current=polib.pofile(str(base/'genius.master.help.sv.reviewed.po'))
(b/'review-baseline-part-28.po').write_text(str(current))
p=polib.pofile(str(b/'review-baseline-part-28.po'))
translations={
676:'wait (sekunder)',
677:'Väntar det angivna antalet sekunder. <varname>sekunder</varname> måste vara ett icke-negativt tal. Noll godtas; då händer inget annat än att händelser i användargränssnittet eventuellt behandlas.',
678:'Sedan version 1.0.18 kan <varname>sekunder</varname> vara ett tal som inte är ett heltal. <userinput>wait(0.1)</userinput> väntar då i en tiondels sekund.',
681:'Returnerar Genius-versionen som en horisontell 3-vektor med huvudversionen först, sedan delversionen och slutligen korrigeringsnivån.',
688:'Gränsen för den absoluta toleransen som används av funktionen <link linkend="gel-function-AdaptiveGaussKronrod"><function>AdaptiveGaussKronrod</function></link>, standardalgoritmen för <link linkend="gel-function-NumericalIntegral"><function>NumericalIntegral</function></link>. Algoritmen körs tills felet blir mindre än det största värdet av den absoluta toleransen och den relativa toleransen multiplicerad med integralens approximationsvärde.',
689:'Från och med version 1.0.28.',
692:'Det högsta antalet iterationer som används av funktionen <link linkend="gel-function-AdaptiveGaussKronrod"><function>AdaptiveGaussKronrod</function></link>, standardalgoritmen för <link linkend="gel-function-NumericalIntegral"><function>NumericalIntegral</function></link>. När gränsen nås skrivs ett felmeddelande ut och null returneras.',
695:'Gränsen för den relativa toleransen som används av funktionen <link linkend="gel-function-AdaptiveGaussKronrod"><function>AdaptiveGaussKronrod</function></link>, standardalgoritmen för <link linkend="gel-function-NumericalIntegral"><function>NumericalIntegral</function></link>. Algoritmen körs tills felet blir mindre än det största värdet av den absoluta toleransen och den relativa toleransen multiplicerad med integralens approximationsvärde.',
697:'ChopTolerance = tal',
700:'ContinuousNumberOfTries = tal',
}
excluded={679,680,682,683,686,687,690,691,693,694,696,699}
rows=[]
for i in range(676,701):
 e=p[i-1]
 cur=e.msgstr
 new=translations.get(i,cur)
 if cur!=new:e.msgstr=new
 note=('GEL-ankare, funktionsnamn eller teknisk parameter; lämnas exakt som i källan.' if i in excluded else ('Granskad. Det översättningsbara metavariabelnamnet har lokaliserats; funktionsnamn och syntax bevaras.' if cur!=new and i in {676,697,700} else ('Rättad för betydelse och idiomatisk svenska; DocBook-markup, kodvärden och tekniska namn bevaras.' if cur!=new else 'Granskad mot aktuell källa och sammanhang; lämnas oförändrad.')))
 rows.append({'po_entry':i,'msgid':e.msgid,'current':cur,'proposed':new,'changed':cur!=new,'nontranslatable_code_example':i in excluded,'reviewed':True,'review_note':note})
assert len(rows)==25
assert sum(r['changed'] for r in rows)==8
p.save(str(base/'genius.master.help.sv.reviewed.po'))
for name,data in [('row-review-part-28.json',rows),('review-changes-part-28.json',[{'po_entry':r['po_entry'],'msgid':r['msgid'],'current':r['current'],'proposed':r['proposed']} for r in rows if r['changed']]),('reviewed-changes-part-28.json',[{'po_entry':r['po_entry'],'msgid':r['msgid'],'translation':r['proposed'],'reason':r['review_note']} for r in rows if r['changed']])]:
 (b/name).write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'reviewed_rows':25,'user_visible_pairs_reviewed':25-len(excluded),'changed':sum(r['changed'] for r in rows),'unchanged_user_visible_entries':sum(not r['changed'] and not r['nontranslatable_code_example'] for r in rows),'technical_entries_left_exact':len(excluded)},ensure_ascii=False))
