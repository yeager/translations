import json
from pathlib import Path
import polib
base=Path('/home/yeager/.codex/worktrees/gnome-publish-20261205/GNOME-granskning/genius/master/help');b=base/'batch-2026-12-06';p=polib.pofile(str(base/'genius.master.help.sv.reviewed.po'))
translations={
252:'Omvänd division. Motsvarar alltså <userinput>b/a</userinput>.',
254:'Elementvis omvänd division.',
256:'Modulooperatorn. Den aktiverar inte <link linkend="genius-gel-modular-evaluation">moduloläget</link>, utan returnerar bara resten vid heltalsdivisionen <userinput>a/b</userinput>.',
258:'Elementvis modulooperator. Returnerar resten av heltalsdivisionen <userinput>a./b</userinput>, utförd elementvis.',
260:'Operator för modulär beräkning. Uttrycket <varname>a</varname> beräknas modulo <varname>b</varname>. Se <xref linkend="genius-gel-modular-evaluation"/>. Vissa funktioner och operatorer beter sig annorlunda modulo ett heltal.',
262:'Fakultetsoperatorn. Motsvarar <userinput>1*...*(n-2)*(n-1)*n</userinput>.',
264:'Dubbelfakultetsoperatorn. Motsvarar <userinput>1*...*(n-4)*(n-2)*n</userinput>.',
266:'Likhetsoperatorn. Returnerar <constant>true</constant> om <varname>a</varname> och <varname>b</varname> är lika, annars <constant>false</constant>.',
268:'Olikhetsoperatorn. Returnerar <constant>true</constant> om <varname>a</varname> inte är lika med <varname>b</varname>, annars <constant>false</constant>.',
270:'Alternativ olikhetsoperator. Returnerar <constant>true</constant> om <varname>a</varname> inte är lika med <varname>b</varname>, annars <constant>false</constant>.',
272:'Operatorn för mindre än eller lika med returnerar <constant>true</constant> om <varname>a</varname> är mindre än eller lika med <varname>b</varname>, annars <constant>false</constant>. Den kan kedjas, till exempel så här: <userinput>a &lt;= b &lt;= c</userinput> (den kan också kombineras med mindre än-operatorn).',
274:'Operatorn för större än eller lika med returnerar <constant>true</constant> om <varname>a</varname> är större än eller lika med <varname>b</varname>, annars <constant>false</constant>. Den kan kedjas, till exempel så här: <userinput>a &gt;= b &gt;= c</userinput> (den kan också kombineras med större än-operatorn).'
}
rows=[]
for i in range(251,276):
 e=p[i-1];cur=e.msgstr;proposed=translations.get(i,cur);code=i in {251,253,255,257,259,261,263,265,267,269,271,273,275}
 if cur!=proposed:e.msgstr=proposed
 rows.append({'po_entry':i,'msgid':e.msgid,'current':cur,'proposed':proposed,'changed':cur!=proposed,'nontranslatable_code_example':code,'reviewed':True,'review_note':('Kodexemplet granskades mot Genius-help; GEL-operatorer och operandordning lämnades exakt oförändrade.' if code else ('Terminologi, grammatik eller operatorbeskrivning rättad; variabler, konstantvärden och markup bevarade.' if cur!=proposed else 'Granskad i sammanhanget; befintlig formulering fungerar och lämnas oförändrad.'))})
assert len(rows)==25 and sum(x['changed'] for x in rows)==12
p.save(str(base/'genius.master.help.sv.reviewed.po'))
(b/'row-review-part-11.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
(b/'review-changes-part-11.json').write_text(json.dumps([{'po_entry':x['po_entry'],'msgid':x['msgid'],'current':x['current'],'proposed':x['proposed']} for x in rows if x['changed']],ensure_ascii=False,indent=2)+'\n')
(b/'reviewed-changes-part-11.json').write_text(json.dumps([{'po_entry':x['po_entry'],'msgid':x['msgid'],'translation':x['proposed'],'reason':x['review_note']} for x in rows if x['changed']],ensure_ascii=False,indent=2)+'\n')
print('reviewed',len(rows),'semantic',sum(not x['nontranslatable_code_example'] for x in rows),'changed',sum(x['changed'] for x in rows),'code',sum(x['nontranslatable_code_example'] for x in rows))
