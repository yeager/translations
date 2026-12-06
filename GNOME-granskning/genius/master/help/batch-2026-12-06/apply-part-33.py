import json
from pathlib import Path
import polib
base=Path('/home/yeager/.codex/worktrees/gnome-publish-20261205/GNOME-granskning/genius/master/help');b=base/'batch-2026-12-06';p0=polib.pofile(str(base/'genius.master.help.sv.reviewed.po'));(b/'review-baseline-part-33.po').write_text(str(p0));p=polib.pofile(str(b/'review-baseline-part-33.po'))
tr={
802:'Anger vilka variabelnamn som används som standardnamn av <link linkend="genius-gel-function-list-plotting">funktioner för ytgrafer</link> med <link linkend="gel-function-SurfacePlot"><function>SurfacePlot</function></link>. Observera att <varname>z</varname> inte avser den beroende (lodräta) axeln utan den oberoende komplexa variabeln <userinput>z=x+iy</userinput>.',
805:'Ställer in visningsgränserna för ytgrafer. (Se <link linkend="gel-function-SurfacePlot"><function>SurfacePlot</function></link>.)',
808:'Anger om pilarna i vektorfältsdiagrammet ska ha normaliserad längd. Om värdet är true (sant) visar vektorfältet endast riktning, inte storlek. (Se <link linkend="gel-function-VectorfieldPlot"><function>VectorfieldPlot</function></link>.)',
810:'VectorfieldTicks = [lodräta,vågräta]',
811:'Ställer in antalet lodräta och vågräta skalstreck i ett vektorfältsdiagram. (Se <link linkend="gel-function-VectorfieldPlot"><function>VectorfieldPlot</function></link>.)',
815:'Catalans konstant, ungefär 0.915... Den definieras som serien där termerna är <userinput>((-1))^k)/((2*k+1)^2)</userinput>, där <varname>k</varname> löper från 0 till oändligheten.',
820:'Eulers konstant gamma, ibland kallad Euler–Mascheronis konstant.',
821:'Se <ulink url="https://en.wikipedia.org/wiki/Euler-Mascheroni_constant">Wikipedia</ulink>, <ulink url="http://planetmath.org/MascheroniConstant">PlanetMath</ulink> eller <ulink url="http://mathworld.wolfram.com/Euler-MascheroniConstant.html">MathWorld</ulink> för mer information.',
825:'Se <ulink url="https://en.wikipedia.org/wiki/Golden_ratio">Wikipedia</ulink>, <ulink url="http://planetmath.org/GoldenRatio">PlanetMath</ulink> eller <ulink url="http://mathworld.wolfram.com/GoldenRatio.html">MathWorld</ulink> för mer information.'}
excluded={803,806,809,813,817,822};rows=[]
for i in range(801,826):
 e=p[i-1];cur=e.msgstr;new=tr.get(i,cur)
 if cur!=new:e.msgstr=new
 note=('GEL-ankare eller tekniskt parameternamn; lämnas exakt som i källan.' if i in excluded else ('Granskad. Översättningsbara metavariabler har lokaliserats; funktionsnamn och syntax bevaras.' if i==810 else ('Rättad för betydelse och idiomatisk svenska; DocBook-markup och tekniska värden bevaras.' if cur!=new else 'Granskad mot aktuell källa och sammanhang; lämnas oförändrad.')))
 rows.append({'po_entry':i,'msgid':e.msgid,'current':cur,'proposed':new,'changed':cur!=new,'nontranslatable_code_example':i in excluded,'reviewed':True,'review_note':note})
assert len(rows)==25 and sum(r['changed'] for r in rows)==9
p.save(str(base/'genius.master.help.sv.reviewed.po'))
for name,data in [('row-review-part-33.json',rows),('review-changes-part-33.json',[{'po_entry':r['po_entry'],'msgid':r['msgid'],'current':r['current'],'proposed':r['proposed']} for r in rows if r['changed']]),('reviewed-changes-part-33.json',[{'po_entry':r['po_entry'],'msgid':r['msgid'],'translation':r['proposed'],'reason':r['review_note']} for r in rows if r['changed']])]: (b/name).write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'reviewed_rows':25,'user_visible_pairs_reviewed':19,'changed':9,'unchanged_user_visible_entries':10,'technical_anchors_left_exact':6},ensure_ascii=False))
