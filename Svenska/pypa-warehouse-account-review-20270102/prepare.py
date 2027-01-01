from pathlib import Path
import polib,json
p=Path(__file__).parent
po=polib.pofile(str(p/'original.po'))
fixes={
'Cannot add collaborator. Organization is not in good standing.':
'Det går inte att lägga till medarbetaren eftersom organisationens status inte tillåter det.',
'Invalid token: not an organization invitation token':
'Ogiltig token: gäller inte en organisationsinbjudan',
'Invalid token: not a collaboration invitation token':
'Ogiltig token: gäller inte en samarbetsinbjudan',
'Invalid token: not a login confirmation token':
'Ogiltig token: gäller inte en inloggningsbekräftelse',
'Invalid token: not an email verification token':
'Ogiltig token: gäller inte en e-postverifiering',
'Expired token: request a new project role invitation':
'Utgången token: begär en ny inbjudan till en projektroll',
'Request a new project role invitation':
'Begär en ny inbjudan till en projektroll',
'You must first enable <a href="%(href)s">two-factor authentication</a> on your account before requesting an organization.':
'Du måste först aktivera <a href="%(href)s">tvåfaktorsautentisering</a> på ditt konto innan du ansöker om ett organisationskonto.',
'You have already submitted the maximum number of Organization requests (${count}).':
'Du har redan skickat in det högsta tillåtna antalet ansökningar om organisationskonton (${count}).',
}
changes=[];focus=polib.POFile();focus.metadata={'Language':'sv','Content-Type':'text/plain; charset=UTF-8'}
for e in po:
 if e.obsolete or e.fuzzy or e.msgid not in fixes:continue
 new=fixes[e.msgid]
 changes.append(dict(context=e.msgctxt,source=e.msgid,before=e.msgstr,after=new))
 e.msgstr=new;focus.append(polib.POEntry(msgctxt=e.msgctxt,msgid=e.msgid,msgstr=new))
assert len(changes)==8,len(changes)
po.save(str(p/'submitted.po'));focus.save(str(p/'focused.po'))
(p/'changes.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2)+'\n')
(p/'text.txt').write_text('\n'.join(e.msgstr for e in focus)+'\n')
print('Prepared',len(changes))
