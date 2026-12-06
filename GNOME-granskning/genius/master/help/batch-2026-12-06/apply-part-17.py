import json,subprocess
from pathlib import Path
import polib
base=Path('/home/yeager/.codex/worktrees/gnome-publish-20261205/GNOME-granskning/genius/master/help');b=base/'batch-2026-12-06';p=polib.pofile(str(b/'review-baseline-part-17.po'))
tr={
401:'Referenser förklaras bäst med ett exempel: <_:programlisting-1/> Då innehåller <varname>a</varname> värdet 2. Du kan också skapa en referens till en funktion: <_:programlisting-2/> ger värdet 4.',
403:'När en variabel refereras för första gången skapas den i den aktuella kontexten, om den inte redan finns där. Om vi till exempel definierar funktionen <userinput>function f(k) = (*k=2)</userinput> som sätter variabeln till 2, skapar anropet <userinput>f(&amp;n)</userinput> variabeln <varname>n</varname> och kör sedan funktionen <function>f</function>, som sätter variabeln till 2. Därför behöver vi inte skriva något i stil med <userinput>n=0;f(&amp;n)</userinput>. En ny variabel skapas i den aktuella kontexten även om det finns en variabel med samma namn i en högre kontext, till exempel den globala. Efter <_:programlisting-1/> har variabeln <varname>n</varname> alltså fortfarande värdet 3, inte 2. Det beror på att när <function>g</function> refererar till <varname>n</varname>, skapas variabeln på nytt i <function>g</function>s kontext. Sedan sätter <function>f</function> <varname>n</varname> till 2, och värdet 2 skrivs ut. Den globala variabeln <varname>n</varname> påverkas inte. Med referenser kan vi alltså hämta värden från funktioner utan att uttryckligen deklarera variablerna. Vi riskerar inte heller att ändra globala variabler som användaren kan behöva till något annat.',
404:'L-värden',
406:'Identifierare. Här skulle vi tilldela variabeln <varname>a</varname> ett värde.',
407:'Dereferering av en identifierare. Detta ändrar värdet på variabeln som <varname>a</varname> pekar på.',
409:'En del av en matris. Regionen anges på vanligt sätt med @()-operatorn. Den kan omfatta en enskild post eller ett helt område i matrisen.',
410:'Ett l-värde är vänsterledet i en tilldelning. Med andra ord är l-värdet det som du tilldelar ett värde. Giltiga l-värden är: <_:variablelist-1/>',
412:'Exempel: <_:programlisting-1/> Observera att <literal>:=</literal> och <literal>=</literal> vanligtvis kan användas omväxlande, utom när tilldelningen ingår i ett villkor. Använd därför helst <literal>:=</literal> för tilldelning och <literal>==</literal> för jämförelse.',
413:'Avancerad programmering i GEL',
415:'Om funktionen upptäcker ett fel kan den avbrytas. Vid vanliga fel, till exempel argument av fel typ, kan du få funktionsberäkningen att misslyckas genom att lägga till satsen <literal>bailout</literal>. Om något har gått riktigt fel och du vill avsluta den pågående beräkningen helt kan du använda <literal>exception</literal>.',
416:'function f(M) = (\n  if not IsMatrix (M) then (\n    error ("M är ingen matris!");\n    bailout\n  );\n  ...\n)\n',
417:'Om du till exempel vill kontrollera funktionsargument kan du använda följande kod. <_:programlisting-1/>',
418:'Syntax på toppnivån',
419:'Syntaxen skiljer sig något mellan satser på toppnivån och satser inom parenteser eller funktioner. På toppnivån körs satsen när du trycker på Retur, precis som på kommandoraden. Tänk därför på program som sekvenser av rader, som om de hade skrivits in på kommandoraden. Du behöver framför allt inte skriva något avskiljningstecken i slutet av raden (såvida raden inte ingår i flera satser inom parenteser). Om en sats på toppnivån inte avslutas med ett avskiljningstecken skrivs resultatet ut när satsen har körts.',
423:'Till exempel skriver <_:programlisting-1/> först ut värdet från funktionsdefinitionen (en representation av funktionen, här <computeroutput>(`(x)=(x^2))</computeroutput>) och därefter det förväntade värdet 9. Lägg till ett avskiljningstecken efter funktionsdefinitionen för att undvika detta. <_:programlisting-2/> Om du behöver ha ett avskiljningstecken i funktionen måste du omsluta den med parenteser. Till exempel: <_:programlisting-3/>',
424:'if Something() then\n  DoSomething()\nelse\n  DoSomethingElse()\n',
425:'Följande kod ger ett fel om den skrivs in på toppnivån i ett program, men fungerar i en funktion. <_:programlisting-1/>'}
code_unchanged={402,405,408,411,420,421,422};code_restored={424};rows=[]
for i in range(401,426):
 e=p[i-1];cur=e.msgstr;new=tr.get(i,cur)
 if cur!=new:e.msgstr=new
 iscode=i in code_unchanged or i in code_restored
 if i in code_unchanged:note='GEL-kodexemplet jämfördes med aktuell genius.xml och lämnades exakt oförändrat.'
 elif i in code_restored:note='Befintlig översättning hade översatt exempelfunktionernas identifierare. Källkodsexemplet återställdes exakt från genius.xml.'
 elif cur!=new:note='Ändrad efter kontroll av betydelse, Genius-terminologi och idiomatik; DocBook-markup, kodidentifierare och funktionsnamn bevaras.'
 else:note='Granskad i sammanhanget; översättningen fungerar och lämnas oförändrad.'
 rows.append({'po_entry':i,'msgid':e.msgid,'current':cur,'proposed':new,'changed':cur!=new,'nontranslatable_code_example':iscode,'reviewed':True,'review_note':note})
assert len(rows)==25 and all(p[i-1].msgstr==tr[i] for i in tr)
p.save(str(base/'genius.master.help.sv.reviewed.po'))
(b/'row-review-part-17.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
(b/'review-changes-part-17.json').write_text(json.dumps([{'po_entry':r['po_entry'],'msgid':r['msgid'],'current':r['current'],'proposed':r['proposed']} for r in rows if r['changed']],ensure_ascii=False,indent=2)+'\n')
(b/'reviewed-changes-part-17.json').write_text(json.dumps([{'po_entry':r['po_entry'],'msgid':r['msgid'],'translation':r['proposed'],'reason':r['review_note']} for r in rows if r['changed']],ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'reviewed':len(rows),'user_facing':25-len(code_unchanged)-len(code_restored),'changed':sum(r['changed'] for r in rows),'unchanged_user_facing':sum(not r['changed'] and not r['nontranslatable_code_example'] for r in rows),'code_examples_unchanged':len(code_unchanged),'code_examples_restored_to_source':len(code_restored)},ensure_ascii=False))
