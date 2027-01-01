from pathlib import Path
import polib,json
p=Path(__file__).parent
po=polib.pofile(str(p/'original.po'))
fixes={
'{opinion.opinion_display}s with {opinion.review.author}s review of {source}':
'Granskningsyttrande om {opinion.review.author}s granskning av {source}: {opinion.opinion_display}',
'{user} {opinion.opinion_display}s with {opinion.review.author}s review of <{link}|{source.title_text_display}>':
'{user} har lämnat ett yttrande om {opinion.review.author}s granskning av <{link}|{source.title_text_display}>: {opinion.opinion_display}',
'Enable same access level to these sections. Example: View role + Contracting = read-only contracting access.':
'Använd samma åtkomstnivå för dessa avsnitt. Exempel: rollen Visa + Avtal = skrivskyddad åtkomst till avtalsavsnittet.',
'Project form reviewer-roles users can update next approval approvers if any approvers assigned':
'Användare med granskarroller för projektformuläret kan ändra vilka som ska godkänna nästa steg, om godkännare har tilldelats',
'Project form approvers can access the project in Draft, Approval state and after approval state':
'De som godkänner projektformuläret har åtkomst till projektet i utkastfasen, under godkännandet och efter godkännandet',
'This link will only remain active for %(timeout)s and will lead you to profile page after verification.':
'Länken är endast giltig i %(timeout)s och tar dig till profilsidan efter verifieringen.',
}
changes=[];focus=polib.POFile();focus.metadata={'Language':'sv','Content-Type':'text/plain; charset=UTF-8'}
for e in po:
 if e.obsolete or e.fuzzy or e.msgid not in fixes:continue
 new=fixes[e.msgid]
 changes.append(dict(context=e.msgctxt,source=e.msgid,before=e.msgstr,after=new))
 e.msgstr=new
 focus.append(polib.POEntry(msgctxt=e.msgctxt,msgid=e.msgid,msgstr=new))
assert len(changes)==len(fixes),(len(changes),len(fixes))
po.save(str(p/'submitted.po'));focus.save(str(p/'focused.po'))
(p/'changes.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2)+'\n')
(p/'text.txt').write_text('\n'.join(e.msgstr for e in focus)+'\n')
print('Prepared',len(changes))
