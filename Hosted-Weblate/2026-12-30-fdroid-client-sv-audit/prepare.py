import polib,json,re
from pathlib import Path
p=Path(__file__).resolve().parent
live=polib.pofile(str(p/'live.po'))
targets={
 1:'F-Droid Basic',
 3:'F-Nightly Basic',
 82:'Kalendrar, uppgifter, klockor och anteckningar',
 90:'Webbläsare, VPN-tjänster, proxyservrar och brandväggar',
 96:'Uppdaterad %1$s',
 129:'Dagligen även via mobildata',
 167:'Automatiskt beviljade (%d)',
 168:'Vid körning (%d)',
 269:'Skicka ett e-postmeddelande till upphovspersonen',
 326:'Visa arkiverade appar och föråldrade appversioner',
 345:'Grundläggande autentisering',
 354:'Din enhet är inte ansluten till samma Wi-Fi-nätverk som det lokala förrådet du just lade till. Försök ansluta till följande nätverk: %s',
 450:'Privileged Extension',
 451:'Aviserar när en manuell åtgärd krävs för att gå över från Privileged Extension.',
 482:'Ta bort installationshistoriken',
}
out=polib.POFile();out.metadata=live.metadata
delta=[]
for i,t in targets.items():
 e=live[i]
 assert e.msgstr and not e.msgid_plural and e.msgstr!=t
 assert re.findall(r'%(?:\d+\$)?[a-z]',e.msgid)==re.findall(r'%(?:\d+\$)?[a-z]',t),(i,t)
 delta.append({'index':i,'context':e.msgctxt,'source':e.msgid,'before':e.msgstr,'after':t})
 out.append(polib.POEntry(msgctxt=e.msgctxt,msgid=e.msgid,msgstr=t,flags=e.flags,occurrences=e.occurrences))
out.save(str(p/'review.po'))
(p/'delta.json').write_text(json.dumps(delta,ensure_ascii=False,indent=2)+'\n')
(p/'text.txt').write_text('\n'.join(e.msgstr for e in out)+'\n')
