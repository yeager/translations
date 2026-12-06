import json
from pathlib import Path
import polib
base=Path('/home/yeager/.codex/worktrees/gnome-publish-20261205/GNOME-granskning/genius/master/help')
b=base/'batch-2026-12-06'
p=polib.pofile(str(b/'review-baseline-part-24.po'))
tr={
577:'IsValue (argument)',
580:'Parse (sträng)',
581:'Tolkar en sträng utan att beräkna den. Observera att vissa beräkningar görs redan när strängen tolkas.',
583:'SetFunctionFlags (identifierare,flaggor...)',
584:'Ange flaggor för en funktion; för närvarande <literal>"PropagateMod"</literal> och <literal>"NoModuloArguments"</literal>. Om <literal>"PropagateMod"</literal> är aktiverad beräknas funktionens kropp med modulär aritmetik när funktionen anropas i ett block som har beräknats med modulär aritmetik (med <literal>mod</literal>). Om <literal>"NoModuloArguments"</literal> är aktiverad beräknas funktionens argument aldrig med modulär aritmetik.',
586:'SetHelp (identifierare,kategori,beskrivning)',
587:'Anger kategorin och beskrivningstexten som visas i hjälpen för en funktion.',
589:'SetHelpAlias (identifierare,alias)',
590:'Skapar ett alias för hjälpen.',
592:'chdir (katalog)',
593:'Ändrar den aktuella katalogen, precis som kommandot <command>cd</command>.',
596:'Returnerar den aktuella Unix-tiden som ett flyttal med mikrosekunders precision, det vill säga antalet sekunder sedan den 1 januari 1970.',
599:'display (sträng,uttryck)',
600:'Visar en sträng och ett uttryck, åtskilda av ett kolon.'
}
excluded={576,579,582,585,588,591,594,598}
rows=[]
for i in range(576,601):
 e=p[i-1];cur=e.msgstr;new=tr.get(i,cur)
 if cur!=new:e.msgstr=new
 note=('GEL-funktionsankare; teknisk identifierare och ankarlänk bevaras oförändrade.' if i in excluded else ('Granskad. Översättningsbara metavariabler har svenskats; GEL-funktionsnamn och syntax bevaras.' if i in tr and i in {577,580,583,586,589,592,599} else ('Rättad för betydelse och idiomatisk svenska; DocBook-markup och tekniska värden bevaras.' if cur!=new else 'Granskad mot aktuell källa och sammanhang; lämnas oförändrad.')))
 rows.append({'po_entry':i,'msgid':e.msgid,'current':cur,'proposed':new,'changed':cur!=new,'nontranslatable_code_example':i in excluded,'reviewed':True,'review_note':note})
assert len(rows)==25
p.save(str(base/'genius.master.help.sv.reviewed.po'))
for name,data in [('row-review-part-24.json',rows),('review-changes-part-24.json',[{'po_entry':r['po_entry'],'msgid':r['msgid'],'current':r['current'],'proposed':r['proposed']} for r in rows if r['changed']]),('reviewed-changes-part-24.json',[{'po_entry':r['po_entry'],'msgid':r['msgid'],'translation':r['proposed'],'reason':r['review_note']} for r in rows if r['changed']])]: (b/name).write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'reviewed_rows':25,'user_facing_pairs':17,'changed':sum(r['changed'] for r in rows),'unchanged_user_facing':sum(not r['changed'] and not r['nontranslatable_code_example'] for r in rows),'technical_identifier_rows':len(excluded)},ensure_ascii=False))
