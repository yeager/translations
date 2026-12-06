from pathlib import Path
import json, polib
base=Path('/home/yeager/.codex/worktrees/gnome-publish-20261205/GNOME-granskning/genius/master/help')
batch=base/'batch-2026-12-06'
po=polib.pofile(str(base/'genius.master.help.sv.reviewed.po'))
entries={
206:'Du kan utföra aritmetiska operationer på funktioner och tillämpa vissa funktioner med ett argument, till exempel <link linkend="gel-function-exp"><function>exp</function></link> eller <link linkend="gel-function-ln"><function>ln</function></link>, på dem. Till exempel ger <_:programlisting-1/> en funktion som tar <varname>x</varname> och returnerar <userinput>exp(sin(x)*cos(x)+4)</userinput>. Det motsvarar i praktiken att skriva <_:programlisting-2/> Detta är användbart när du snabbt vill definiera funktioner. Om du till exempel vill skapa funktionen <varname>f</varname> som utför operationen ovan skriver du: <_:programlisting-3/> Du kan också använda detta när du ritar grafer. Om du till exempel vill rita grafen för sinus i kvadrat skriver du: <_:programlisting-4/>',
207:'Alla funktioner kan inte användas så här. När du till exempel använder en binär operation måste funktionerna ha samma antal argument.',
210:'GEL hanterar flera kommandon och funktioner på ett annat sätt än många andra språk. I GEL måste du kedja kommandon med en avskiljaroperator. Om du vill skriva mer än ett uttryck måste du alltså använda operatorn <literal>;</literal> mellan uttrycken. Då beräknas båda uttrycken, men bara resultatet av det andra (eller det sista, om det finns fler än två uttryck) returneras. Anta att du skriver: <_:programlisting-1/> Uttrycket ger resultatet 5.',
211:'Ibland behöver du använda parenteser för att göra uttrycket entydigt, särskilt om <literal>;</literal> inte är den yttersta operatorn. Detta skiljer sig från andra programmeringsspråk, där <literal>;</literal> avslutar satser, medan det i GEL är en binär operator. Om du kan Pascal känns det här naturligt. Genius låter dig dock i viss mån behandla operatorn som en satsavslutare. Om ett <literal>;</literal> står sist i en parentes eller ett block lägger Genius till <constant>null</constant>, som om du hade skrivit <userinput>;null</userinput>. Det är användbart om du inte vill returnera något värde från en loop eller hanterar returvärdet på annat sätt.',
212:'Om du skriver uttryck i en programfil behöver du inte lägga till semikolon. Genius skriver då ut returvärdet varje gång uttrycket körs. Det fungerar på samma sätt när du skriver på kommandoraden. Tänk dock på att funktionskroppen består av ett enda uttryck. Om den är lång behöver du därför vanligtvis omsluta den med parenteser.',
214:'# Det här är bara en kommentar\n# varje kommentarrad måste inledas med ett eget nummertecken\n# på nästa rad tilldelar vi x värdet 123\nx=123;\n',
215:'Precis som i andra skriptspråk inleder <literal>#</literal> en kommentar i GEL, det vill säga text som inte ska beräknas. Allt efter nummertecknet ignoreras fram till radslutet. Till exempel: <_:programlisting-1/>',
216:'Modulär beräkning',
217:'Genius har stöd för modulär aritmetik. Om du vill använda den lägger du till ”mod &lt;heltal&gt;” efter uttrycket. Exempel: <userinput>2^(5!) * 3^(6!) mod 5</userinput> Du kan också utföra modulär aritmetik genom att först beräkna med heltal och sedan använda operatorn <literal>%</literal> för att få resten. Det kan dock ta lång tid eller vara omöjligt med stora tal. Till exempel fungerar <userinput>10^(10^10) % 6</userinput> inte eftersom exponenten är för stor, medan <userinput>10^(10^10) mod 6</userinput> beräknas omedelbart. I det första uttrycket försöker programmet först beräkna heltalet <userinput>10^(10^10)</userinput> och sedan hitta resten efter division med 6. I det andra uttrycket sker hela beräkningen modulo 6 från början.',
220:'Inverser till tal modulo ett heltal beräknas genom att skriva talen som rationella tal (om den önskade inversen finns). Exempel: <_:programlisting-1/> Modulär beräkning fungerar även med matriser: du kan beräkna inverser och potenser samt dividera matriser. Exempel: <_:programlisting-2/> Resultatet bör bli identitetsmatrisen, eftersom B är inversen till A modulo 5.',
222:'Vissa funktioner, till exempel <link linkend="gel-function-sqrt"><function>sqrt</function></link> och <link linkend="gel-function-log"><function>log</function></link>, fungerar annorlunda i moduloläge. Då fungerar de som sina diskreta motsvarigheter i den heltalsring du har valt. Till exempel: <_:programlisting-1/> <function>sqrt</function> returnerar då alla möjliga kvadratrötter.',
223:'Kedja inte mod-operatorer, utan placera operatorn sist i beräkningen. Då utförs alla beräkningar i uttrycket till vänster modulo det angivna talet. Om du placerar en mod-operator inuti en annan får du oväntade resultat. Om du bara vill beräkna resten för ett enda tal och själv styra när resten tas fram använder du operatorn <literal>%</literal>. Om du behöver kedja flera uttryck i modulär aritmetik med olika divisorer är det bäst att dela upp beräkningen i flera uttryck och använda tillfälliga variabler, så att en mod-operator inte hamnar inuti en annan.',
225:'Allt i GEL är i grunden ett uttryck. Uttryck sätts ihop med olika operatorer. Som vi har sett är även avskiljaren en binär operator i GEL. Här följer en lista över GEL-operatorerna.'
}
rows=[]
for i in range(201,226):
 e=po[i-1]
 current=e.msgstr
 proposed=entries.get(i,current)
 is_code=i in {202,203,204,205,209,218,219,221}
 if proposed!=current:e.msgstr=proposed
 rows.append({'po_entry':i,'msgid':e.msgid,'current':current,'proposed':proposed,'changed':current!=proposed,'nontranslatable_code_example':is_code,'reviewed':True,'review_note':('Kodexemplet granskades mot sammanhanget; syntax och identifierare är oförändrade.' if is_code else ('Tydlig kvalitetsbrist rättad; tekniska namn, markup och argument bevarade.' if current!=proposed else 'Granskad i sammanhanget; befintlig formulering fungerar och lämnas oförändrad.'))})
assert len(rows)==25 and sum(r['changed'] for r in rows)==13
po.save(str(base/'genius.master.help.sv.reviewed.po'))
(batch/'row-review-part-9.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
(batch/'review-changes-part-9.json').write_text(json.dumps([{'po_entry':r['po_entry'],'msgid':r['msgid'],'current':r['current'],'proposed':r['proposed']} for r in rows if r['changed']],ensure_ascii=False,indent=2)+'\n')
(batch/'reviewed-changes-part-9.json').write_text(json.dumps([{'po_entry':r['po_entry'],'msgid':r['msgid'],'translation':r['proposed'],'reason':r['review_note']} for r in rows if r['changed']],ensure_ascii=False,indent=2)+'\n')
print('reviewed',len(rows),'changed',sum(r['changed'] for r in rows),'code',sum(r['nontranslatable_code_example'] for r in rows))
