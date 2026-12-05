import json
from pathlib import Path
import polib

p=Path(__file__).parent
po_path=p/'evolution.gnome-51.sv.reviewed.po'
original_path=p/'evolution.gnome-51.sv.original.po'
pot_path=p/'pot-before-batch-21-2026-12-05.pot'
manifest_path=p/'row-review-progress.json'
po=polib.pofile(str(po_path)); original=polib.pofile(str(original_path)); pot=polib.pofile(str(pot_path))
manifest=json.loads(manifest_path.read_text())
rows=manifest['reviewed_keys']; by_index={r['po_index']:r for r in rows}
new_indices=[i for i in range(1680,len(pot)) if i not in by_index][:80]
if len(new_indices)!=80 or new_indices[0]!=1680 or new_indices[-1]!=1761:
    raise SystemExit(f'Unexpected selection: {new_indices[:3]} … {new_indices[-3:]} ({len(new_indices)})')
fixes={
1680:'Hämtar memon att rensa bort från memolistan ”%s”',
1681:'Hämtar uppgifter att rensa bort från uppgiftslistan ”%s”',
1682:'Rensar bort evenemang från kalendern ”%s”',
1683:'Rensar bort memon från memolistan ”%s”',
1684:'Rensar bort uppgifter från uppgiftslistan ”%s”',
1685:'Rensar bort evenemang',
1686:'Rensar bort memon',
1687:'Rensar bort uppgifter',
1688:'Rensar bort slutförda uppgifter',
1698:'Evenemangets tidpunkt har passerat',
1699:'Evenemanget kan inte redigeras eftersom den valda kalendern inte kunde öppnas',
1700:'Evenemanget kan inte redigeras eftersom den valda kalendern är skrivskyddad',
1701:'Ändringar du gör i evenemanget skickas inte till deltagarna eftersom du inte är organisatör',
1702:'Startdatumet är inte giltigt',
1703:'Starttiden är inte giltig',
1704:'Slutdatumet är inte giltigt',
1705:'Sluttiden är inte giltig',
1706:'Anger om kategorier ska visas',
1708:'Anger om tidszonen ska visas',
1710:'Anger om dagsagendan ska visas',
1712:'Anger om evenemanget ska pågå hela dagen',
1713:'Visa tiden som _upptagen',
1714:'Anger om tiden ska visas som upptagen',
1716:'Klassificera som publikt',
1720:'Klassificera som konfidentiellt',
1730:'Evenemang — %s',
1732:'Memot kan inte redigeras eftersom den valda memolistan inte kunde öppnas',
1733:'Memot kan inte redigeras eftersom den valda memolistan är skrivskyddad',
1734:'Ändringar du gör i memot skickas inte till deltagarna eftersom du inte är organisatör',
1741:'Bilagor hämtas fortfarande. Vänta tills hämtningen är klar',
1742:'Bilagan ”%s” kan inte hittas. Ta gärna bort den från listan',
1743:'Bilagan ”%s” har en ogiltig URI. Ta gärna bort den från listan',
1750:'Deltagaren ”%s” finns inte i deltagarlistan',
1751:'Du har inte behörighet att ta bort deltagaren ”%s”',
1755:'Anger om deltagarlistan ska visas',
1757:'Anger om rollfältet ska visas',
1759:'Anger om OSA-fältet ska visas',
}
notes={
1680:'Replaced the incorrect “tömma memon” with the project-consistent “rensa bort”; the operation removes calendar entries from a memo list.',
1681:'Replaced the incorrect “tömma uppgifter” with the project-consistent “rensa bort”.',
1682:'“Purge” removes events from the calendar; “rensa bort” is clear Swedish.',
1683:'“Purge” removes memos from the list; “rensa bort” is clear Swedish.',
1684:'“Purge” removes tasks from the list; “rensa bort” is clear Swedish.',
1685:'Replaced the literal and incorrect “tömmer evenemang” with an idiomatic removal action.',
1686:'Replaced the literal and incorrect “tömmer memon” with an idiomatic removal action.',
1687:'Replaced the literal and incorrect “tömmer uppgifter” with an idiomatic removal action.',
1688:'“Expunging” means removing completed tasks from the task list; “rensa bort” states the action naturally.',
1698:'Rephrased the warning as a natural Swedish statement that the event time has passed.',
1699:'Translated “selected” as “vald” for the calendar choice and corrected the clause structure.',
1700:'Translated “selected” as “vald” for the calendar choice and corrected the clause structure.',
1701:'Rephrased the warning naturally while preserving why attendees will not receive the changes.',
1702:'Rephrased the invalid-date error concisely.',
1703:'Rephrased the invalid-time error concisely.',
1704:'Rephrased the invalid-date error concisely.',
1705:'Rephrased the invalid-time error concisely.',
1706:'Replaced the awkward “Växlar huruvida” tooltip wording with a clear setting description.',
1708:'Replaced the awkward “Växlar huruvida” tooltip wording with a clear setting description.',
1710:'Replaced the awkward “Växlar huruvida” tooltip wording with a clear setting description.',
1712:'Clarified that this option makes the event last the whole day.',
1713:'Added the definite form “tiden” for the event time; kept the Busy accelerator on a non-Nordic letter.',
1714:'Replaced the awkward “Växlar huruvida” tooltip wording with a clear setting description.',
1716:'Matched the neuter event classification used by the adjacent “Publikt” label.',
1720:'Matched the neuter event classification used by “Publikt” and “Privat”.',
1730:'The editor title is for a calendar event without attendees, not necessarily a meeting.',
1732:'Changed “markerade” to “valda” for a selected memo list and corrected the subordinate clause.',
1733:'Changed “markerade” to “valda” for a selected memo list.',
1734:'Rephrased the warning naturally while preserving why attendees will not receive the changes.',
1741:'Simplified the message and used a direct, natural instruction to wait for attachments to finish downloading.',
1742:'Corrected the noun phrase and translated the request politely with “Ta gärna bort”.',
1743:'Corrected “har inte en giltig URI” to “har en ogiltig URI”; preserved URI.',
1750:'Removed the repeated word “deltagare” and made the missing attendee clear.',
1751:'Rephrased the rights error in natural Swedish.',
1755:'Clarified that the toggle shows or hides the attendee list.',
1757:'Replaced the awkward “Växlar huruvida” tooltip wording with a clear setting description.',
1759:'Replaced the awkward “Växlar huruvida” tooltip wording with a clear setting description.',
}
for i,t in fixes.items(): po[i].msgstr=t
po[1752].msgstr_plural={0:'Misslyckades med att ta bort den markerade deltagaren',1:'Misslyckades med att ta bort de markerade deltagarna'}
po.save(str(po_path))
for i in new_indices:
 e=po[i];o=original[i]
 corrected=e.msgstr!=o.msgstr or e.msgstr_plural!=o.msgstr_plural
 row={'msgid':pot[i].msgid,'msgctxt':pot[i].msgctxt or None,'po_index':i,'result':'corrected' if corrected else 'reviewed-no-change','reviewed_date':'2026-12-05','batch':'batch-21'}
 if i in notes:row['review_note']=notes[i]
 rows.append(row)
rows.sort(key=lambda r:r['po_index'])
manifest['reviewed_keys']=rows;manifest['reviewed_count']=len(rows);manifest['remaining_count']=len(pot)-len(rows)
corrected=sum(po[i].msgstr!=original[i].msgstr or po[i].msgstr_plural!=original[i].msgstr_plural for i in new_indices)
manifest.setdefault('batches',[]).append({'batch':'batch-21','range':'POT entries 1680–1761, excluding previously reviewed entries 1695–1696','rows_reviewed':len(new_indices),'corrected':corrected,'reviewed_no_change':len(new_indices)-corrected,'already_reviewed_rows_skipped':[1695,1696],'follow_up_harmonizations':[]})
manifest_path.write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n')
print('Batch 21',len(new_indices),'rows;',corrected,'corrected;',len(new_indices)-corrected,'unchanged; progress',len(rows),'/',len(pot),'remaining',len(pot)-len(rows))
