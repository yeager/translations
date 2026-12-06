import json
from pathlib import Path
import polib
base=Path('/home/yeager/.codex/worktrees/gnome-publish-20261205/GNOME-granskning/genius/master/help');b=base/'batch-2026-12-06';p0=polib.pofile(str(base/'genius.master.help.sv.reviewed.po'));(b/'review-baseline-part-34.po').write_text(str(p0));p=polib.pofile(str(b/'review-baseline-part-34.po'))
tr={
828:'Tyngdaccelerationen vid havsytan, uttryckt i meter per sekundkvadrat. Standardvärdet för tyngdaccelerationen är 9.80665. Tyngdaccelerationen där du befinner dig kan skilja sig på grund av höjden och att jorden varken är helt rund eller har jämn massfördelning.',
832:'Basen för den naturliga logaritmen. <userinput>e^x</userinput> är exponentialfunktionen <link linkend="gel-function-exp"><function>exp</function></link>. Värdet är ungefär 2.71828182846... Talet kallas ibland Eulers tal, men även andra tal kallas Eulers tal. Ett exempel är gammakonstanten: <link linkend="gel-function-EulerConstant"><function>EulerConstant</function></link>.',
833:'Se <ulink url="https://en.wikipedia.org/wiki/E_(mathematical_constant)">Wikipedia</ulink>, <ulink url="http://planetmath.org/E">PlanetMath</ulink> eller <ulink url="http://mathworld.wolfram.com/e.html">MathWorld</ulink> för mer information.',
837:'Se <ulink url="https://en.wikipedia.org/wiki/Pi">Wikipedia</ulink>, <ulink url="http://planetmath.org/Pi">PlanetMath</ulink> eller <ulink url="http://mathworld.wolfram.com/Pi.html">MathWorld</ulink> för mer information.',
842:'Beräknar ett tals absolutbelopp. Om <varname>x</varname> är komplext är absolutbeloppet dess modul, det vill säga avståndet från <varname>x</varname> till origo. Detta motsvarar <userinput>|x|</userinput>.',
843:'Se <ulink url="https://en.wikipedia.org/wiki/Absolute_value">Wikipedia</ulink>, <ulink url="http://planetmath.org/AbsoluteValue">PlanetMath (absolutbelopp)</ulink>, <ulink url="http://planetmath.org/ModulusOfComplexNumber">PlanetMath (modul)</ulink>, <ulink url="http://mathworld.wolfram.com/AbsoluteValue.html">MathWorld (absolutbelopp)</ulink> eller <ulink url="http://mathworld.wolfram.com/ComplexModulus.html">MathWorld (komplex modul)</ulink> för mer information.',
846:'Ersätter tal som är mycket nära noll med noll.'}
excluded={826,827,830,831,834,835,839,840,844,845,847,848};rows=[]
for i in range(826,851):
 e=p[i-1];cur=e.msgstr;new=tr.get(i,cur)
 if cur!=new:e.msgstr=new
 note=('GEL-funktionsnamn, matematisk konstant eller funktionssignatur; lämnas exakt som i källan.' if i in excluded else ('Granskad. Varumärkesnamn och länkmarkup bevaras; uppräkningen har gjorts idiomatisk.' if i in {833,837,843} and cur!=new else ('Rättad för betydelse, grammatik eller idiomatisk svenska; markup och tekniska värden bevaras.' if cur!=new else 'Granskad mot aktuell källa och sammanhang; lämnas oförändrad.')))
 rows.append({'po_entry':i,'msgid':e.msgid,'current':cur,'proposed':new,'changed':cur!=new,'nontranslatable_code_example':i in excluded,'reviewed':True,'review_note':note})
assert len(rows)==25 and sum(r['changed'] for r in rows)==7
p.save(str(base/'genius.master.help.sv.reviewed.po'))
for name,data in [('row-review-part-34.json',rows),('review-changes-part-34.json',[{'po_entry':r['po_entry'],'msgid':r['msgid'],'current':r['current'],'proposed':r['proposed']} for r in rows if r['changed']]),('reviewed-changes-part-34.json',[{'po_entry':r['po_entry'],'msgid':r['msgid'],'translation':r['proposed'],'reason':r['review_note']} for r in rows if r['changed']])]: (b/name).write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'reviewed_rows':25,'user_visible_pairs_reviewed':13,'changed':7,'unchanged_user_visible_entries':6,'function_identifiers_left_exact':12},ensure_ascii=False))
