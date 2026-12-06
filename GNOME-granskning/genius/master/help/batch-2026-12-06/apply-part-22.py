import json
from pathlib import Path
import polib
base=Path('/home/yeager/.codex/worktrees/gnome-publish-20261205/GNOME-granskning/genius/master/help');b=base/'batch-2026-12-06';p=polib.pofile(str(b/'review-baseline-part-22.po'))
tr={
527:'Ställer en fråga och visar användaren en lista med knappar (eller en valmeny i textläge). Returnerar indexet för den knapp som användaren trycker på, räknat från 1: den första knappen ger 1, den andra 2 och så vidare. Om användaren stänger fönstret eller bara trycker på Retur i textläge returneras <constant>null</constant>. Programmet väntar på användarens svar innan det fortsätter.',
528:'Från och med version 1.0.10.',
532:'Ställer en fråga och låter användaren mata in en sträng som sedan returneras. Om användaren avbryter eller stänger fönstret returneras <constant>null</constant>. Programmet väntar tills användaren svarar. Om <varname>standard</varname> anges är värdet förifyllt, så att användaren kan trycka på Retur direkt (från och med version 1.0.6).',
535:'Sammansätter <function>f</function> och <function>g</function> och returnerar en funktion som motsvarar deras sammansättning.',
539:'Sammansätt funktionen med sig själv <varname>n</varname> gånger och beräkna resultatet med <varname>x</varname> som argument. Om <varname>n</varname> är 0 returneras <varname>x</varname>. Exempel: <_:screen-1/>',
541:'Evaluate (sträng)',
545:'Hämtar det aktuella modulovärdet från kontexten utanför funktionen. Om koden utanför funktionen till exempel kördes med operatorn <literal>mod</literal>, returnerar funktionen det modulovärde som användes. Normalt körs den anropade funktionens kropp inte med modulär aritmetik. Den här inbyggda funktionen gör det möjligt för GEL-funktioner att ta hänsyn till modulär aritmetik.',
548:'Identitetsfunktion som returnerar argumentet. Den motsvarar <userinput>function Identity(x)=x</userinput>.',
550:'IntegerFromBoolean (booleskt värde)'
}
excluded={529,533,534,536,537,538,540,543,544,546,547,549};rows=[]
for i in range(526,551):
 e=p[i-1];cur=e.msgstr;new=tr.get(i,cur)
 if cur!=new:e.msgstr=new
 note=('GEL-funktionsnamn, matematisk variabel eller kodexempel; jämfört med genius.xml och lämnat oförändrat.' if i in excluded else ('Granskad. Översättningsbara metavariabler översätts; funktionsidentifierare och tekniska värden bevaras.' if i in {526,530,531,541,550} else ('Ändrad för tydligare och idiomatisk svenska; DocBook-markup och källans tekniska innebörd bevaras.' if cur!=new else 'Granskad mot källan och i sitt sammanhang; lämnas oförändrad.')))
 rows.append({'po_entry':i,'msgid':e.msgid,'current':cur,'proposed':new,'changed':cur!=new,'nontranslatable_code_example':i in excluded,'reviewed':True,'review_note':note})
assert len(rows)==25
p.save(str(base/'genius.master.help.sv.reviewed.po'))
for name,data in [('row-review-part-22.json',rows),('review-changes-part-22.json',[{'po_entry':r['po_entry'],'msgid':r['msgid'],'current':r['current'],'proposed':r['proposed']} for r in rows if r['changed']]),('reviewed-changes-part-22.json',[{'po_entry':r['po_entry'],'msgid':r['msgid'],'translation':r['proposed'],'reason':r['review_note']} for r in rows if r['changed']])]: (b/name).write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'reviewed_rows':25,'user_facing_pairs':13,'changed':sum(r['changed'] for r in rows),'unchanged_user_facing':sum(not r['changed'] and not r['nontranslatable_code_example'] for r in rows),'literal_code_entries':len(excluded)},ensure_ascii=False))
