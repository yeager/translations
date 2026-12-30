import json,polib
from pathlib import Path
p=Path(__file__).resolve().parent
src=json.loads((p.parent/'cacti-stream-completion/changes-200.json').read_text())
fix={
260:'Användarnamnet som gatewayen använder för att logga in på enheten när den saknar profil för autentiseringsuppgifter.',
262:'Hur gatewayen säkrar anslutningen. För att verifiera enhetens certifikat måste CA-certifikatet som utfärdade det finnas i gatewayens betrodda certifikatlager (se gatewayens README).',
266:'Protobuf bevarar 64-bitarsräknare exakt. Välj JSON IETF för enheter som saknar stöd för Protobuf.',
267:'I samplingsläget skickas varje värde vid varje intervall, vilket Cactis grafer behöver. Vid ändring skickas värden bara när de ändras.',
268:'Hur ofta enheten skickar varje värde. Boost lagrar varje sampel, så ett intervall som är kortare än datakällornas steglängd skapar fler Boost-rader utan att ge fler detaljer.',
}
out=polib.POFile();out.metadata=polib.pofile(str(p.parent/'cacti-stream-completion/review-200.po')).metadata
delta=[]
for r in src:
 if r['index'] not in fix:continue
 t=fix[r['index']];delta.append(dict(r,previous=r['after'],after=[t]))
 out.append(polib.POEntry(msgid=r['source'][0],msgstr=t,msgctxt=r.get('context')))
assert len(delta)==len(fix)
out.save(str(p/'review.po'))
(p/'changes.json').write_text(json.dumps(delta,ensure_ascii=False,indent=2)+'\n')
(p/'text.txt').write_text('\n'.join(fix.values())+'\n')
