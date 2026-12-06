import json
from pathlib import Path
import polib
base=Path('/home/yeager/.codex/worktrees/gnome-publish-20261205/GNOME-granskning/genius/master/help')
b=base/'batch-2026-12-06'
p=polib.pofile(str(base/'genius.master.help.sv.reviewed.po'))
translations={
302:'Hämta en rad från en matris (eller flera rader om <varname>b</varname> är en vektor).',
306:'Hämta en kolumn från en matris (eller flera kolumner om <varname>c</varname> är en vektor).',
309:'Hämta ett element ur en matris som behandlas som en vektor. Matrisen genomsöks radvis.',
312:'Skapa en vektor från <varname>a</varname> till <varname>b</varname> (eller ange ett rad- eller kolumnintervall för <literal>@</literal>-operatorn). Om du till exempel vill hämta raderna 2 till 4 i matrisen <varname>A</varname> kan du göra så här: <_:programlisting-1/>. <userinput>2:4</userinput> returnerar vektorn <userinput>[2,3,4]</userinput>.',
315:'Skapa en vektor från <varname>a</varname> till <varname>c</varname> med <varname>b</varname> som steglängd. Exempel: <_:programlisting-1/>',
316:'När talen är flyttal, till exempel <userinput>1.0:0.4:3.0</userinput>, blir resultatet som väntat, trots att fem upprepade additioner av 0.4 till 1.0 i själva verket ger ett värde som är en aning större än 3.0. Det beror på hur flyttal lagras i bas 2 (0.4 går inte att representera exakt; det lagrade värdet är en aning större). Hanteringen är densamma som i slingorna for, sum och prod. Om slutvärdet ligger mindre än <userinput>2^-20</userinput> gånger steglängden från slutpunkten används slutpunkten, eftersom vi antar att skillnaden beror på avrundningsfel. Metoden är inte perfekt, men fungerar i de flesta fall. Kontrollen görs bara från och med version 1.0.18, så koden kan köras annorlunda i äldre versioner. Använd exakta rationella tal för att slippa problemet; använd eventuellt <function>float</function> om du vill få flyttal som slutresultat. Till exempel ger <userinput>1:2/5:3</userinput> rätt resultat. <userinput>float(1:2/5:3)</userinput> ger dessutom flyttal och är en aning mer exakt än <userinput>1.0:0.4:3.0</userinput>.',
319:'Gör <varname>a</varname> till ett imaginärt tal (multiplicera <varname>a</varname> med den imaginära enheten). Det imaginära talet <varname>i</varname> skrivs vanligen som <userinput>1i</userinput>. Uttrycket ovan motsvarar alltså <_:programlisting-1/>',
323:'Byt plats på värdena i <varname>a</varname> och <varname>b</varname>. Funktionen kan för närvarande inte användas på intervall av matriselement. Den returnerar <constant>null</constant>. Funktionen finns från och med version 1.0.13.',
325:'Öka variabeln <varname>a</varname> med 1. Om <varname>a</varname> är en matris ökas varje element med 1. Detta motsvarar <userinput>a=a+1</userinput>, men går något snabbare. Funktionen returnerar <constant>null</constant>. Funktionen finns från och med version 1.0.13.'
}
code={301,303,305,307,308,310,311,313,314,317,318,320,322,324}
rows=[]
for i in range(301,326):
 e=p[i-1];cur=e.msgstr;proposed=translations.get(i,cur)
 if cur!=proposed:e.msgstr=proposed
 rows.append({'po_entry':i,'msgid':e.msgid,'current':cur,'proposed':proposed,'changed':cur!=proposed,'nontranslatable_code_example':i in code,'reviewed':True,'review_note':('GEL-uttrycket kontrollerades mot aktuell genius.xml och lämnades exakt oförändrat.' if i in code else ('Översättningen rättades efter kontroll mot källtext, GEL-semantik och termminne; DocBook-markup och tekniska värden bevaras.' if cur!=proposed else 'Granskad i sammanhanget; befintlig formulering fungerar och lämnas oförändrad.'))})
assert len(rows)==25 and sum(x['changed'] for x in rows)==9
p.save(str(base/'genius.master.help.sv.reviewed.po'))
(b/'row-review-part-13.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
(b/'review-changes-part-13.json').write_text(json.dumps([{'po_entry':x['po_entry'],'msgid':x['msgid'],'current':x['current'],'proposed':x['proposed']} for x in rows if x['changed']],ensure_ascii=False,indent=2)+'\n')
(b/'reviewed-changes-part-13.json').write_text(json.dumps([{'po_entry':x['po_entry'],'msgid':x['msgid'],'translation':x['proposed'],'reason':x['review_note']} for x in rows if x['changed']],ensure_ascii=False,indent=2)+'\n')
print('reviewed',len(rows),'semantic',sum(not x['nontranslatable_code_example'] for x in rows),'changed',sum(x['changed'] for x in rows),'code',sum(x['nontranslatable_code_example'] for x in rows))
