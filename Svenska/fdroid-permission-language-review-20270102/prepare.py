from pathlib import Path
import sys,json,time,polib
p=Path(__file__).parent
sys.path.insert(0,str(p.parent/'local-l10n-review-20261228'))
from weblate_api import download
en=json.loads(download('f-droid','website','en'));time.sleep(1)
sv=json.loads(download('f-droid','website','sv'))
fixes={
'permdesc_recordAudio':'Appen kan spela in ljud med mikrofonen när appen används.',
'permdesc_cameraOpenCloseListener':'Appen kan ta emot återanrop när en kamera öppnas eller stängs, och få veta vilken app som öppnar den.',
'permdesc_broadcastSticky':'Tillåter att appen skickar beständiga sändningar som finns kvar efter att sändningen har avslutats. Vid överdriven användning kan mobilen bli långsam eller instabil eftersom den använder för mycket minne.',
'permdesc_bind_connection_service':'Tillåter att appen använder telefonitjänster för att ringa och ta emot samtal.',
'permdesc_queryAllPackages':'Tillåter att appen ser alla installerade paket.',
'permdesc_readInstallSessions':'Tillåter att appen läser installationssessioner och ser uppgifter om pågående paketinstallationer.',
'permdesc_updatePackagesWithoutUserAction':'Tillåter att appen utan användarens medverkan uppdaterar appar som den själv tidigare har installerat.',
'permdesc_use_sip':'Tillåter att appen ringer och tar emot SIP-samtal.',
'permlab_use_sip':'ringa och ta emot SIP-samtal',
'permdesc_setAlarm':'Tillåter att appen ställer in ett alarm i en installerad väckarklocka. Vissa väckarklockor har inte stöd för den här funktionen.',
'permdesc_nfcTransactionEvent':'Tillåter att appen tar emot information om transaktioner på ett säkert element (Secure Element).',
'permdesc_removeDrmCertificates':'Tillåter att appen tar bort DRM-certifikat. Vanliga appar bör aldrig behöva den här behörigheten.',
'permdesc_uninstall_shortcut':'Tillåter att appen tar bort genvägar från startskärmen utan användarens medverkan.',
'permdesc_readCellBroadcasts':'Tillåter att appen läser cellutsändningsmeddelanden som enheten tar emot. I vissa områden skickas cellutsändningsvarningar för att varna vid nödsituationer. Skadliga appar kan störa enhetens prestanda eller funktion när en sådan varning tas emot.',
'permdesc_bindCellBroadcastService':'Tillåter att appen ansluter till modulen för cellutsändning för att vidarebefordra meddelanden när de tas emot. I vissa områden skickas cellutsändningsvarningar för att varna vid nödsituationer. Skadliga appar kan störa enhetens prestanda eller funktion när en sådan varning tas emot.',
'permlab_readCellBroadcasts':'läsa cellutsändningsmeddelanden',
}
po=polib.POFile();po.metadata={'Language':'sv','Content-Type':'text/plain; charset=UTF-8'}
changes=[]
for k,v in fixes.items():
 old=sv['permissions'][k];source=en['permissions'][k]
 if old==v:continue
 sv['permissions'][k]=v
 changes.append(dict(key='permissions.'+k,source=source,before=old,after=v))
 po.append(polib.POEntry(msgctxt='permissions.'+k,msgid=source,msgstr=v))
(p/'candidate.json').write_text(json.dumps(sv,ensure_ascii=False,indent=2)+'\n')
(p/'changes.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2)+'\n')
po.save(str(p/'focused.po'))
(p/'text.txt').write_text('\n'.join(e.msgstr for e in po)+'\n')
print('Prepared',len(changes))
