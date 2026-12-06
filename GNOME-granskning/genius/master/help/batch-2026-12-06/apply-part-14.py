import json
from pathlib import Path
import polib
base=Path('/home/yeager/.codex/worktrees/gnome-publish-20261205/GNOME-granskning/genius/master/help');b=base/'batch-2026-12-06'
p=polib.pofile(str(base/'genius.master.help.sv.reviewed.po'))
tr={
327:'Öka variabeln <varname>a</varname> med <varname>b</varname>. Om <varname>a</varname> är en matris ökas varje element. Det motsvarar <userinput>a=a+b</userinput>, men går något snabbare. Funktionen returnerar <constant>null</constant>. Funktionen finns från och med version 1.0.13.',
328:'Det är med operatorn @() som operatorn : blir som mest användbar. Då kan du ange områden i en matris. Uttrycket a@(2:4,6) anger raderna 2, 3 och 4 i kolumn 6. Uttrycket a@(,1:2) ger de två första kolumnerna i en matris. Du kan också tilldela värden via operatorn @(), så länge högerledet är en matris som motsvarar områdets storlek eller ett värde av någon annan typ.',
329:'Jämförelseoperatorerna kan grupperas enligt vanlig matematisk notation; de är alltså inte strikt binära (med undantag för operatorn &lt;=&gt;, som fungerar som vanligt). Exempelvis är (1&lt;x&lt;=y&lt;5) ett giltigt booleskt uttryck och betyder (1&lt;x och x≤y och y&lt;5)',
330:'Observera att den unära minusoperatorn har lägre prioritet än exponentieringen. Därför betyder <userinput>-1^k</userinput> egentligen <userinput>-(1)^k</userinput>. Om du vill skriva <userinput>(-1)^k</userinput> måste du använda parenteser. Äldre versioner av Genius tolkade <userinput>-1^k</userinput> enligt en särskild regel, men den regeln var olämplig och togs bort i version 1.0.28. Lägg till parenteser om du är osäker.',
334:'Syntax: <_:programlisting-1/> Om <literal>else</literal> utelämnas och <literal>uttryck1</literal> ger <constant>false</constant> eller 0, returneras <literal>NULL</literal>.',
338:'Exempel: <_:programlisting-1/> Observera att <literal>=</literal> omvandlas till <literal>==</literal> om det används i uttrycket för <literal>if</literal>, så <_:programlisting-2/> tolkas så här: <_:programlisting-3/>',
340:'While-slingor',
342:'Syntax: <_:programlisting-1/> Slingorna liknar motsvarigheterna i andra språk. I GEL är de här konstruktionerna uttryck och måste därför ge ett returvärde. De returnerar resultatet av den sista iterationen eller <literal>NULL</literal> om ingen iteration utfördes. I det booleska uttrycket omvandlas <literal>=</literal> till <literal>==</literal> på samma sätt som i en <literal>if</literal>-sats.',
343:'For-slingor',
344:'for &lt;identifierare&gt; = &lt;från&gt; to &lt;till&gt; do &lt;slingkropp&gt;\nfor &lt;identifierare&gt; = &lt;från&gt; to &lt;till&gt; by &lt;steglängd&gt; do &lt;slingkropp&gt;',
346:'Syntax: <_:programlisting-1/> En slinga där identifieraren får alla värden från <literal>&lt;från&gt;</literal> till <literal>&lt;till&gt;</literal>, eventuellt med en steglängd som inte är 1. Sådana slingor är snabbare, smidigare och mer kompakta än vanliga slingor som den ovan, men mindre flexibla. Identifieraren måste vara en identifierare och kan inte vara en dereferering. När slingan är klar har identifieraren sitt sista värde, eller <literal>&lt;från&gt;</literal> om slingkroppen aldrig kördes. Variabeln är alltid initierad efter en slinga och kan därför användas säkert. Dessutom måste <literal>&lt;från&gt;</literal>, <literal>&lt;till&gt;</literal> och <literal>&lt;steglängd&gt;</literal> vara icke-komplexa värden. Värdet <literal>&lt;till&gt;</literal> behöver inte nås, men slingan går aldrig förbi det. Till exempel skriver följande ut udda tal från 1 till 19: <_:programlisting-2/>',
349:'När något av värdena är ett flyttal görs den avslutande kontrollen med en tolerans på 2^-20 gånger steglängden. Det innebär att den sista iterationen ändå körs även om slingan passerar slutvärdet med upp till 2^-20 gånger steglängden som anges efter ”by” ovan. Därför ger <_:programlisting-1/> det förväntade resultatet, trots att tio upprepade additioner av 0.1 ger ett värde som är lite större än 1.0. Det beror på hur flyttal lagras i bas 2: 0.1 kan inte representeras exakt och det lagrade värdet är därför lite större. Metoden är inte helt exakt, men fungerar i de flesta fall. Använd exakta rationella tal om du vill undvika problemet, till exempel: <_:programlisting-2/> Den här kontrollen görs bara från och med version 1.0.16, så koden kan köras annorlunda i äldre versioner.',
350:'Foreach-slingor'
}
code={326,335,336,337,345,347,348}
rows=[]
for i in range(326,351):
 e=p[i-1];cur=e.msgstr;new=tr.get(i,cur)
 if cur!=new:e.msgstr=new
 rows.append({'po_entry':i,'msgid':e.msgid,'current':cur,'proposed':new,'changed':cur!=new,'nontranslatable_code_example':i in code,'reviewed':True,'review_note':('GEL-syntaxexempel kontrollerades mot aktuell genius.xml och lämnades exakt oförändrat.' if i in code else ('Ändrad efter kontroll av betydelse, Genius-terminologi och idiomatik; DocBook-markup, syntaxord och värden bevaras.' if cur!=new else 'Granskad i sammanhanget; befintlig formulering fungerar och lämnas oförändrad.'))})
assert len(rows)==25 and sum(x['changed'] for x in rows)==10
p.save(str(base/'genius.master.help.sv.reviewed.po'))
(b/'row-review-part-14.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
(b/'review-changes-part-14.json').write_text(json.dumps([{'po_entry':x['po_entry'],'msgid':x['msgid'],'current':x['current'],'proposed':x['proposed']} for x in rows if x['changed']],ensure_ascii=False,indent=2)+'\n')
(b/'reviewed-changes-part-14.json').write_text(json.dumps([{'po_entry':x['po_entry'],'msgid':x['msgid'],'translation':x['proposed'],'reason':x['review_note']} for x in rows if x['changed']],ensure_ascii=False,indent=2)+'\n')
print('reviewed',len(rows),'user-visible',sum(not x['nontranslatable_code_example'] for x in rows),'changed',sum(x['changed'] for x in rows),'code',sum(x['nontranslatable_code_example'] for x in rows))
