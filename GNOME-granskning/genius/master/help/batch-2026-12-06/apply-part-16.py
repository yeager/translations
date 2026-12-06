import json
from pathlib import Path
import polib
base=Path('/home/yeager/.codex/worktrees/gnome-publish-20261205/GNOME-granskning/genius/master/help'); b=base/'batch-2026-12-06'; p=polib.pofile(str(base/'genius.master.help.sv.reviewed.po'))
tr={
377:'Funktioner fungerar precis som variabler. Därför kan du definiera om funktioner lokalt. Normalt går det inte att definiera om skyddade variabler och funktioner på toppnivån, men lokalt går det. Exempel på en session: <_:screen-1/>',
381:'Funktioner och variabler som definieras på toppnivån är globala och synliga överallt. Som nämnts ändrar funktionen <function>f</function> inte värdet på <varname>a</varname> till 5. <_:programlisting-1/> Ibland behöver en funktion ändå ändra en global variabel. Använd då funktionen <link linkend="gel-function-set"><function>set</function></link>. Om du skickar en sträng eller en citerad identifierare till funktionen ställs variabeln in globalt (på toppnivån). Om du till exempel vill ge <varname>a</varname> värdet 3 kan du anropa: <_:programlisting-2/> eller: <_:programlisting-3/>',
382:'Funktionen <function>set</function> ändrar alltid den globala variabeln på toppnivån. Det går inte att ändra en lokal variabel i en funktion från en underfunktion. Om du behöver göra det måste du skicka variabeln som referens.',
384:'Kort sagt, med mer tekniska ord: Genius använder flera numrerade kontexter. Toppnivån är kontext 0 (noll). När en funktion anropas ökas kontextnumret, och när funktionen returnerar minskas det. En funktion eller variabel är synlig i alla kontexter med högre nummer. Om en variabel definieras i en kontext med lägre nummer skapar en tilldelning till den en ny lokal variabel i den aktuella kontexten. Den blir då synlig i alla kontexter med högre nummer.',
385:'Det finns också verkligt lokala variabler som bara är synliga i den aktuella kontexten. Funktioner som returneras som värden kan också referera till variabler som inte är synliga i en högre kontext, vilket kan orsaka problem. Se avsnitten <link linkend="genius-gel-true-local-variables">Verkligt lokala variabler</link> och <link linkend="genius-gel-returning-functions">Returnera funktioner</link>.',
388:'Som nämnts tidigare finns särskilda variabler som kallas parametrar och som är tillgängliga i alla räckvidder. Så här deklarerar vi en parameter med namnet <varname>foo</varname> och startvärdet 1: <_:programlisting-1/> Från och med då är <varname>foo</varname> global. När du ändrar <varname>foo</varname> inifrån en funktion ändras variabeln i alla kontexter; funktioner har alltså ingen egen kopia av parametervariabler.',
389:'När du avdefinierar en parameter med funktionen <link linkend="gel-function-undefine"> <function>undefine</function></link> slutar den vara en parameter.',
390:'Vissa parametrar är inbyggda och ändrar hur Genius fungerar.',
391:'Returvärden',
392:'Normalt består en funktion av ett eller flera uttryck som skiljs åt av semikolon. Funktionens returvärde är värdet av det sista uttrycket. Det fungerar bra för enkla funktioner, men ibland vill du inte att funktionen ska returnera det senast beräknade värdet. Du kanske till exempel vill returnera ett värde mitt i funktionen. Då kan du använda nyckelordet <literal>return</literal>. <literal>return</literal> tar ett argument: värdet som ska returneras.',
395:'Vissa funktioner kan behöva returnera mer än ett värde. Det kan du göra genom att returnera en vektor med värden, men ofta är det smidigare att skicka en referens till en variabel som argument. Funktionen kan då ändra variabelns värde genom att dereferera referensen. Referenser kan användas till annat också, men detta är deras främsta användning.',
397:'När en funktion returnerar värden via referenser i argumentlistan anger du bara variabelnamnet med ett et-tecken framför. Koden nedan beräknar till exempel ett egenvärde för matrisen <varname>A</varname>, med <varname>x</varname> som första uppskattning av egenvektorn, och lagrar den beräknade egenvektorn i variabeln <varname>v</varname>: <_:programlisting-1/>',
398:'Referenshanteringen och syntaxen liknar C. Operatorn <literal>&amp;</literal> skapar en referens till en variabel, och <literal>*</literal> derefererar variabeln. Båda operatorerna kan bara användas på en identifierare, så <literal>**a</literal> är inte ett giltigt GEL-uttryck.'}
code={376,378,379,380,387,393,396,399,400}; rows=[]
for i in range(376,401):
 e=p[i-1]; cur=e.msgstr; new=tr.get(i,cur)
 if cur!=new:e.msgstr=new
 note=('GEL-kodexemplet jämfördes med aktuell genius.xml och lämnades exakt oförändrat.' if i in code else ('Ändrad efter kontroll av betydelse, Genius-terminologi och idiomatik; DocBook-markup, funktionsnamn och kodvärden bevaras.' if cur!=new else 'Granskad i sammanhanget; översättningen fungerar och lämnas oförändrad.'))
 rows.append({'po_entry':i,'msgid':e.msgid,'current':cur,'proposed':new,'changed':cur!=new,'nontranslatable_code_example':i in code,'reviewed':True,'review_note':note})
assert set(tr).issubset(set(range(376,401))) and len(rows)==25
p.save(str(base/'genius.master.help.sv.reviewed.po'))
(b/'row-review-part-16.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
(b/'review-changes-part-16.json').write_text(json.dumps([{'po_entry':r['po_entry'],'msgid':r['msgid'],'current':r['current'],'proposed':r['proposed']} for r in rows if r['changed']],ensure_ascii=False,indent=2)+'\n')
(b/'reviewed-changes-part-16.json').write_text(json.dumps([{'po_entry':r['po_entry'],'msgid':r['msgid'],'translation':r['proposed'],'reason':r['review_note']} for r in rows if r['changed']],ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'reviewed':len(rows),'user_facing':25-len(code),'changed':sum(r['changed'] for r in rows),'unchanged_user_facing':sum(not r['changed'] and not r['nontranslatable_code_example'] for r in rows),'code_examples':len(code)},ensure_ascii=False))
