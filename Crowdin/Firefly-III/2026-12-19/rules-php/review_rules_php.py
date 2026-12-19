import json, re, html, hashlib, subprocess, xml.etree.ElementTree as ET
from pathlib import Path
import polib
D=Path(__file__).parent
sources=json.loads((D/'rules-php-source-catalog.json').read_text())
old_rows=json.loads((D/'rules-php-swedish-translations-before.json').read_text())
old={str(x['stringId']):x['text'] for x in old_rows}
source_map=json.loads((D/'rules-php-source-map.json').read_text())
target_map=json.loads((D/'rules-php-swedish-export-map.json').read_text())
corrections={
 '14497':'Åtgärden ”:action” i regeln ”:rule” kunde inte tillämpas på transaktionen #:group: :error',
 '14499':'Kunde inte hitta eller skapa etiketten ":tag"',
 '14501':'Etiketten ":tag" är redan kopplad till den här transaktionen',
 '14503':'Granska transaktionen ":title" i Firefly III',
 '14505':'Granska regeln ":title" i Firefly III',
 '14507':'Transaktionen tillhör inte den här användaren',
 '14509':'Den här transaktionen finns inte',
 '14511':'Den här transaktionen saknar budget och kan därför inte tas bort',
 '14513':'Transaktionen saknade kategori och kan därför inte tas bort',
 '14515':'Transaktionen saknar anteckningar som kan tas bort',
 '14519':'Firefly III kan inte utföra åtgärden på en transaktion med flera deltransaktioner',
 '14529':'Något gick snett. Vi beklagar. Kontrollera Firefly III-loggarna',
 '14531':'Konverteringen misslyckades eftersom det inte finns något giltigt motsatt konto med namnet ”:account”',
 '14541':'Transaktionen har redan ”:name” som tillgångskonto på källsidan',
 '14543':'Transaktionen har redan ”:name” som tillgångskonto på mottagarsidan',
 '14561':'Firefly III hittar varken källkontot eller destinationskontot',
 '14565':'Firefly III hittar inte transaktionen på mottagarsidan',
 '14571':'Firefly III hittar ingen spargris som heter ”:name”',
 '14555':'Transaktionen har inga etiketter att ta bort',
 '14557':'Firefly III kan inte hitta etiketten ":tag"',
 '14575':'Etiketten ”:tag” är inte kopplad till den här transaktionen',
 '14577':'Firefly III kan inte hitta budgeten ":name"',
 '14579':'Firefly III kan inte hitta kategorin ":name"',
 '17280':'Det går inte att ta bort noll från spargrisen ”:name”',
 '17284':'Det går inte att lägga till noll i spargrisen ”:name”',
 '18164':'Kunde inte hitta eller skapa destinationskontot ":name"',
 '18765':'Transaktionen är avstämd och kan därför inte ändras',
}
review=[];newmap=dict(target_map)
assert len(sources)==56 and len(source_map)==56 and len(target_map)==56
for row in sources:
 sid=str(row['id']);key=row['identifier'].removeprefix("array['").removesuffix("']")
 src=row['text']; assert source_map.get(key)==src,(sid,key)
 before=old.get(sid,'')
 if sid in corrections: after=corrections[sid]
 else: after=before
 if not before and sid=='18765': after=corrections[sid]
 assert after,('untranslated',sid,key)
 newmap[key]=after
 review.append({'stringId':int(sid),'key':key,'source':src,'before':before,'translation':after,'decision':'new translation' if not before else ('corrected clear linguistic/terminology defect' if before!=after else 'reviewed and retained')})
# Full local reviewed native file derived from official source layout and Crowdin current export.
header=(D/'rules.php.en').read_text(encoding='utf-8').split('return [',1)[0]
php=json.dumps(newmap,ensure_ascii=False)
script=D/'_render_rules.php'
script.write_text('<?php\n$strings = json_decode('+json.dumps(php,ensure_ascii=False)+', true, 512, JSON_THROW_ON_ERROR);\necho '+json.dumps(header,ensure_ascii=False)+';\necho "return ";\nvar_export($strings);\necho ";\\n";\n')
r=subprocess.run(['php',str(script)],capture_output=True,text=True,check=True)
(D/'rules.php.sv-reviewed.php').write_text(r.stdout,encoding='utf-8')
# Build a full review PO and strict source/translation change delta.
po=polib.POFile();po.metadata={'Project-Id-Version':'Firefly III','PO-Revision-Date':'2026-12-19 12:00+0000','Last-Translator':'Swedish translation team','Language-Team':'Swedish','Language':'sv_SE','MIME-Version':'1.0','Content-Type':'text/plain; charset=UTF-8','Content-Transfer-Encoding':'8bit','Plural-Forms':'nplurals=2; plural=(n != 1);'}
for row in review:
 e=polib.POEntry(msgctxt=f"Crowdin:{row['stringId']} {row['key']}",msgid=row['source'],msgstr=row['translation']);po.append(e)
po.save(str(D/'rules-php-reviewed-full.po'))
delta=polib.POFile();delta.metadata=po.metadata.copy()
for row in review:
 if row['before']!=row['translation']:
  delta.append(polib.POEntry(msgctxt=f"Crowdin:{row['stringId']} {row['key']}",msgid=row['source'],msgstr=row['translation']))
delta.save(str(D/'rules-php-delta.po'))
# Structural checks: Laravel placeholders, code identifiers, punctuation markers, and all source-target data.
placeholder=re.compile(r'(?<![A-Za-z0-9_]):[A-Za-z_][A-Za-z0-9_]*')
issues=[]
for row in review:
 src=row['source'];tgt=row['translation']
 if sorted(placeholder.findall(src))!=sorted(placeholder.findall(tgt)):issues.append({'id':row['stringId'],'check':'Laravel placeholders','source':placeholder.findall(src),'target':placeholder.findall(tgt)})
 # The #:group token is a placeholder immediately preceded by literal #.
 if src.count('#:group')!=tgt.count('#:group'):issues.append({'id':row['stringId'],'check':'# group marker'})
 if src.count('\n')!=tgt.count('\n'):issues.append({'id':row['stringId'],'check':'newlines'})
 if bool(src[:1].isspace())!=bool(tgt[:1].isspace()) or bool(src[-1:].isspace())!=bool(tgt[-1:].isspace()):issues.append({'id':row['stringId'],'check':'boundary whitespace'})
# PHP array round-trip must have every key and every local target.
(D/'rules-php-reviewed-map.json').write_text(json.dumps(newmap,ensure_ascii=False,indent=2)+'\n')
parsed=subprocess.run(['php','-r','$x=require $argv[1]; echo json_encode($x, JSON_UNESCAPED_UNICODE|JSON_UNESCAPED_SLASHES);',str(D/'rules.php.sv-reviewed.php')],capture_output=True,text=True,check=True)
rendered=json.loads(parsed.stdout)
for k,v in newmap.items():
 if rendered.get(k)!=v:issues.append({'key':k,'check':'PHP round-trip','expected':v,'actual':rendered.get(k)})
(D/'rules-php-review-decisions.json').write_text(json.dumps(review,ensure_ascii=False,indent=2)+'\n')
(D/'rules-php-structural-check.json').write_text(json.dumps({'entries':len(review),'changedEntries':len(delta),'placeholderPattern':'Laravel :name variables preserved exactly','issues':issues,'passed':not issues},ensure_ascii=False,indent=2)+'\n')
if issues:raise SystemExit(json.dumps(issues,ensure_ascii=False))
print(json.dumps({'entries':len(review),'translatedBefore':len(old),'changedEntries':len(delta),'newTranslations':sum(not x['before'] for x in review),'correctedEntries':sum(bool(x['before']) and x['before']!=x['translation'] for x in review),'retainedAfterReview':sum(x['before']==x['translation'] for x in review),'structuralIssues':len(issues),'targetPHPValid':True},ensure_ascii=False))
