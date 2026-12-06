import json
from pathlib import Path
import polib
base=Path('/home/yeager/.codex/worktrees/gnome-publish-20261205/GNOME-granskning/genius/master/help');b=base/'batch-2026-12-06';p0=polib.pofile(str(base/'genius.master.help.sv.reviewed.po'));(b/'review-baseline-part-32.po').write_text(str(p0));p=polib.pofile(str(b/'review-baseline-part-32.po'))
tr={
776:'Utdataformatet kan vara <literal>normal</literal>, <literal>latex</literal>, <literal>mathml</literal> eller <literal>troff</literal>.',
778:'Detta påverkar framför allt hur matriser och bråk skrivs ut, vilket är användbart när du klistrar in resultat i dokument. Du kan till exempel ställa in detta på latex så här: <_:programlisting-1/>',
780:'ResultsAsFloats = booleskt värde',
783:'ScientificNotation = booleskt värde',
786:'SlopefieldTicks = [lodräta,vågräta]',
787:'Ställer in antalet lodräta och vågräta skalstreck i ett riktningsfältsdiagram. (Se <link linkend="gel-function-SlopefieldPlot"><function>SlopefieldPlot</function></link>.)',
790:'Antal iterationer att pröva för <link linkend="gel-function-InfiniteSum"><function>InfiniteSum</function></link> och <link linkend="gel-function-InfiniteProduct"><function>InfiniteProduct</function></link>.',
793:'Antal steg i följd som måste ligga inom toleransen för <link linkend="gel-function-InfiniteSum"><function>InfiniteSum</function></link> och <link linkend="gel-function-InfiniteProduct"><function>InfiniteProduct</function></link>.',
796:'Tolerans för <link linkend="gel-function-InfiniteSum"><function>InfiniteSum</function></link> och <link linkend="gel-function-InfiniteProduct"><function>InfiniteProduct</function></link>.',
799:'Anger om Genius ska rita ut teckenförklaringarna för <link linkend="genius-gel-function-list-plotting">funktioner för ytgrafer</link>, till exempel <link linkend="gel-function-SurfacePlot"><function>SurfacePlot</function></link>.'}
excluded={779,782,785,788,791,794,797,800};rows=[]
for i in range(776,801):
 e=p[i-1];cur=e.msgstr;new=tr.get(i,cur)
 if cur!=new:e.msgstr=new
 note=('GEL-ankare eller tekniskt parameternamn; lämnas exakt som i källan.' if i in excluded else ('Granskad. Det översättningsbara metavariabelnamnet har lokaliserats; funktionsnamn och syntax bevaras.' if i in {780,783,786} else ('Rättad för betydelse och idiomatisk svenska; DocBook-markup och tekniska värden bevaras.' if cur!=new else 'Granskad mot aktuell källa och sammanhang; lämnas oförändrad.')))
 rows.append({'po_entry':i,'msgid':e.msgid,'current':cur,'proposed':new,'changed':cur!=new,'nontranslatable_code_example':i in excluded,'reviewed':True,'review_note':note})
assert len(rows)==25 and sum(r['changed'] for r in rows)==10
p.save(str(base/'genius.master.help.sv.reviewed.po'))
for name,data in [('row-review-part-32.json',rows),('review-changes-part-32.json',[{'po_entry':r['po_entry'],'msgid':r['msgid'],'current':r['current'],'proposed':r['proposed']} for r in rows if r['changed']]),('reviewed-changes-part-32.json',[{'po_entry':r['po_entry'],'msgid':r['msgid'],'translation':r['proposed'],'reason':r['review_note']} for r in rows if r['changed']])]: (b/name).write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'reviewed_rows':25,'user_visible_pairs_reviewed':17,'changed':10,'unchanged_user_visible_entries':7,'technical_anchors_left_exact':8},ensure_ascii=False))
