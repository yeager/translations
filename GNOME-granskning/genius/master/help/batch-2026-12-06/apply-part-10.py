import json
from pathlib import Path
import polib
base=Path('/home/yeager/.codex/worktrees/gnome-publish-20261205/GNOME-granskning/genius/master/help'); batch=base/'batch-2026-12-06'; p=polib.pofile(str(base/'genius.master.help.sv.reviewed.po'))
translations={
227:'Avskiljaren beräknar både <varname>a</varname> och <varname>b</varname>, men returnerar bara resultatet av <varname>b</varname>.',
229:'Tilldelningsoperatorn. Tilldelar <varname>b</varname> till <varname>a</varname> (<varname>a</varname> måste vara ett giltigt <link linkend="genius-gel-lvalues">l-värde</link>). I ett booleskt uttryck kan operatorn dock tolkas som <literal>==</literal>.',
231:'Tilldelningsoperatorn. Tilldelar <varname>b</varname> till <varname>a</varname> (<varname>a</varname> måste vara ett giltigt <link linkend="genius-gel-lvalues">l-värde</link>). Till skillnad från <literal>=</literal> tolkas den aldrig som <literal>==</literal>.',
233:'Absolutbelopp. Om uttrycket är ett komplext tal är resultatet avståndet från origo. Till exempel: <userinput>|3 * e^(1i*pi)|</userinput> returnerar 3.',
236:'Exponentiering. Beräknar <varname>a</varname> upphöjt till <varname>b</varname>.',
238:'Elementvis exponentiering. Upphöjer varje element i matrisen <varname>a</varname> till <varname>b</varname>. Om <varname>b</varname> är en matris av samma storlek som <varname>a</varname> utförs operationen elementvis. Om <varname>a</varname> är ett tal och <varname>b</varname> en matris skapas en matris av samma storlek som <varname>b</varname>, där <varname>a</varname> upphöjs till varje exponent i <varname>b</varname>.',
240:'Addition. Lägger ihop två tal, matriser, funktioner eller strängar. Om du adderar en sträng till något annat blir resultatet en sträng. Om den ena operanden är en kvadratisk matris och den andra ett tal multipliceras talet med identitetsmatrisen.',
248:'Division. Om <varname>a</varname> och <varname>b</varname> är tal är det här vanlig division. Om de är matriser motsvarar divisionen <userinput>a*b^-1</userinput>.',
250:'Elementvis division. Fungerar som <userinput>a/b</userinput> för tal, men på matriser utförs divisionen element för element.'}
rows=[]
for i in range(226,251):
 e=p[i-1]; cur=e.msgstr; proposed=translations.get(i,cur); code=i in {226,228,230,232,235,237,239,241,243,245,247,249};
 if cur!=proposed:e.msgstr=proposed
 rows.append({'po_entry':i,'msgid':e.msgid,'current':cur,'proposed':proposed,'changed':cur!=proposed,'nontranslatable_code_example':code,'reviewed':True,'review_note':('Kodexemplet granskades mot Genius-help-sammanhanget; syntax och identifierare är oförändrade.' if code else ('Översättningsfel eller tydlig idiomatisk brist rättad; variabler, kod, URI:er och markup bevarade.' if cur!=proposed else 'Granskad i sammanhanget; befintlig formulering fungerar och lämnas oförändrad.'))})
# Correct terminology discovered in the immediate lvalue cross-references; record separately from contiguous batch.
extra=[]
for i,proposed in [(404,'L-värden'),(410,'Ett l-värde är vänsterledet i en tilldelning. Med andra ord är ett l-värde det som tilldelas ett värde. Giltiga l-värden är: <_:variablelist-1/>')]:
 e=p[i-1];cur=e.msgstr
 if i==410: assert '<_:variablelist-1/>' in e.msgid
 e.msgstr=proposed
 extra.append({'po_entry':i,'msgid':e.msgid,'current':cur,'proposed':proposed,'changed':cur!=proposed,'nontranslatable_code_example':False,'reviewed':True,'review_note':'Samma lvalue-term som posterna 229 och 231; rättad för terminologisk konsekvens och begriplighet. DocBook-länkmål/markup bevarade.'})
assert len(rows)==25 and sum(x['changed'] for x in rows)==9
assert len(extra)==2 and all(x['changed'] for x in extra)
p.save(str(base/'genius.master.help.sv.reviewed.po'))
(batch/'row-review-part-10.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
(batch/'review-changes-part-10.json').write_text(json.dumps([{'po_entry':x['po_entry'],'msgid':x['msgid'],'current':x['current'],'proposed':x['proposed']} for x in rows if x['changed']],ensure_ascii=False,indent=2)+'\n')
(batch/'reviewed-changes-part-10.json').write_text(json.dumps([{'po_entry':x['po_entry'],'msgid':x['msgid'],'translation':x['proposed'],'reason':x['review_note']} for x in rows if x['changed']],ensure_ascii=False,indent=2)+'\n')
(batch/'terminology-followups-part-10.json').write_text(json.dumps(extra,ensure_ascii=False,indent=2)+'\n')
print('batch rows',len(rows),'changed',sum(x['changed'] for x in rows),'semantic',sum(not x['nontranslatable_code_example'] for x in rows),'code',sum(x['nontranslatable_code_example'] for x in rows),'term followups',len(extra))
