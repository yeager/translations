import json
from pathlib import Path
from polib import POFile, POEntry
root=Path('.work/transifex-audit/nextcloud-polls')
rows=json.loads((root/'joined-live-after-0006.json').read_text(encoding='utf-8'))[300:350]
fixes={
 '2082aae4448cdd6cb8bcb498e8ef1a88':('48 timmar före utgångsdatumet, om du skapar omröstningen mer än 5 dagar i förväg.','Aktivt tilltal passar i hjälpinformationen och undviker onödig passiv form och upprepning av utgångsdatumet.'),
 '4b7527e919c8912fd21d98e88dd30137':('36 timmar före utgångsdatumet, om du skapar omröstningen mer än 2 men mindre än 5 dagar i förväg.','Aktivt tilltal passar i hjälpinformationen och undviker onödig passiv form och upprepning av utgångsdatumet.'),
 'ba3625f87c03d0d5a34a123ec3265f8e':('48 timmar före det första datumalternativet, om du skapar omröstningen mer än 5 dagar i förväg.','Aktivt tilltal passar i hjälpinformationen och undviker onödig passiv form.'),
 'd7bd086e242a8f801ed7d31fc7716e12':('36 timmar före det första datumalternativet, om du skapar omröstningen mer än 2 men mindre än 5 dagar i förväg.','Aktivt tilltal passar i hjälpinformationen och undviker onödig passiv form.'),
 '75add2d909bd2165c5c76aa973d72ae8':('När anonymitetsinställningen har aktiverats går den inte längre att återställa.','Rättar den onaturliga sammansättningen anonym-inställningen. Innebörden är att det inte går att återställa valet efter aktivering.'),
 '3def978522301820a29bec41bc376ee0':('Gör omröstningen permanent anonym','Knapptexten ska uttrycka att omröstningen blir anonym för gott; permanent anonym är naturligare och tydligare än anonymisera oåterkalleligt.'),
 '6077fe7cb2c68580c584da5bf9fa3a2f':('Överför ägarskapet för omröstningen','Källkoden visar att den här åtgärden överför omröstningens ägarskap till en annan användare.'),
 '08bd8d8c2c6bf95d4d31db5baf7a3658':('Begränsa antalet röster med svaret ”Ja” per alternativ','Ersätter raka citattecken med svenska citattecken runt svarsalternativet och gör antalsbegränsningen tydligare.'),
 'f71046ab1097f17a7c09e5a52add9870':('Sista datum för att lämna förslag','Gör det tydligt att det är sista datum då användare får lämna förslag.'),
 'a6ecca7cd3ba228dba1b04db1daa1c5f':('Visa alltid resultaten','Gör resultatet specifikt för den aktuella omröstningen och harmoniserar med grannsträngarna.'),
 'c9502da8d876cd037d38715c99d902e9':('Dölj resultaten tills omröstningen är stängd','Gör resultatet specifikt för den aktuella omröstningen och harmoniserar med grannsträngarna.'),
 'ceac6f57225151493d0a1ad59f5545b5':('Visa aldrig resultaten','Gör resultatet specifikt för den aktuella omröstningen och harmoniserar med grannsträngarna.'),
 'e06336d44f4309d3fb364b3776d38342':('Begränsa antalet röster med svaret ”Ja” per deltagare','Ersätter raka citattecken med svenska och behåller den versala formen på svaret Ja.'),
 'b81c1236b609000289c19835b07e218a':('Använd uttryckliga nejröster','Svenskt sammansatt ord är naturligare här än ett citatteckensuffix och behåller innebörden explicit Nej-röst.'),
 '287bbd62e010ed3587fe247ddd92c4e7':('Omröstningen ”{pollTitle}” har lagts till','Ersätter raka citattecken med svenska citattecken runt omröstningens titel.'),
 '894abf67c1a150c257297720de01cb42':('Det gick inte att skapa omröstningen ”{pollTitle}”','Ersätter raka citattecken med svenska citattecken runt omröstningens titel.'),
}
review=[]
for pos,row in enumerate(rows,301):
 sid=row['id'];key=sid.rsplit(':s:',1)[1];source=row['source'];before=row['target']
 if set(source)!=set(before):raise SystemExit(f'Plural form mismatch at {pos}')
 target=dict(before);reason='Radgranskad mot källtext, källkod på commit 9f89c3af, svensk terminologi och TM; befintlig översättning är korrekt.'
 if key in fixes:target['other'],reason=fixes[key]
 review.append({'position':pos,'translation_id':row['translation_id'],'string_id':sid,'key':key,'source':source,'previous_target':before,'target':target,'decision':'change' if target!=before else 'keep','reason':reason,'reviewed':True,'context':row.get('context',''),'occurrences':row.get('occurrences',''),'developer_comment':row.get('developer_comment','')})
assert set(fixes)=={r['key'] for r in review if r['decision']=='change'}
po=POFile();po.metadata={'Project-Id-Version':'Nextcloud Polls','PO-Revision-Date':'2026-12-19 13:15+0000','Last-Translator':'Yeager','Language-Team':'Swedish','Language':'sv','MIME-Version':'1.0','Content-Type':'text/plain; charset=UTF-8','Content-Transfer-Encoding':'8bit','Plural-Forms':'nplurals=2; plural=(n != 1);'}
for r in review:po.append(POEntry(msgctxt=r['string_id'],msgid=r['source']['other'],msgstr=r['target']['other']))
po.save(str(root/'batch-0007.sv.po'))
(root/'batch-0007-targets.txt').write_text('\n'.join(f"{r['position']}\t{r['source']}\t=>\t{r['target']}\t{r['decision']}" for r in review)+'\n',encoding='utf-8')
(root/'review-batch-0007.json').write_text(json.dumps({'project':'Nextcloud','resource':'polls','language':'sv','positions':'301-350','reviewed_count':50,'form_count':50,'changed_count':sum(r['decision']=='change' for r in review),'review_flag_set':False,'review_flag_note':'Transifex Swedish team role is translator; reviewer/proofreader flags are not writable.','api_verified':False,'source_commit':'9f89c3af204727d262862c0051dd4da9f7c9f365','rows':review},ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print('review rows',len(review),'changes',sum(r['decision']=='change' for r in review))
