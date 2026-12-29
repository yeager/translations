import json,polib
from pathlib import Path
src=json.load(open('live-warning-review-389/ferret--app.json'))
changes={
"A key file holds these secrets sealed with a passphrase you choose, so it can be kept beside the backups. If they're ever lost, <0>cli.js key recover</0> opens the file with the passphrase and gives them back. On the server, in Ferret's folder (or the container's console):":"En nyckelfil lagrar dessa hemligheter krypterade med en lösenfras som du väljer, så att den kan förvaras tillsammans med säkerhetskopiorna. Om hemligheterna går förlorade kan du återställa dem med <0>cli.js key recover</0>, som öppnar filen med lösenfrasen. Kör kommandot på servern i Ferrets mapp eller i containerns konsol:",
"Already given it back, or don't want these reminders? Let {who} know:":"Har du redan lämnat tillbaka den eller vill du slippa påminnelserna? Meddela {who}:",
"A photo or PDF of a receipt, invoice or order: Ferret reads it, then you add the things on it":"Ett foto eller en PDF av ett kvitto, en faktura eller en beställning. Ferret läser innehållet och sedan lägger du till sakerna som står där.",
"Receipts and manuals you tag in Paperless — each becomes a new thing, or goes onto one you have.":"Kvitton och handböcker som du taggar i Paperless blir antingen nya saker eller läggs till på saker som du redan har.",
"Is it? Mark it back on its page":"Är den återlämnad? Markera den som återlämnad på dess sida."
}
plan=[];p=polib.POFile();p.metadata={'Language':'sv','Content-Type':'text/plain; charset=UTF-8'}
for u in src:
 if len(u['source'])!=1 or u['source'][0] not in changes:continue
 en=u['source'][0];sv=changes.pop(en)
 assert not u['approved']
 plan.append({'url':u['url'],'source':en,'before':u['target'][0],'after':sv})
 p.append(polib.POEntry(msgid=en,msgstr=sv))
assert not changes
Path('ferret-context-392-plan.json').write_text(json.dumps(plan,ensure_ascii=False,indent=2))
Path('ferret-context-392-text.txt').write_text('\n'.join(x['after'] for x in plan))
p.save('ferret-context-392.po')
