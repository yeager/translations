from pathlib import Path
import sys,json,time,polib
p=Path(__file__).parent
sys.path.insert(0,str(p.parent/'local-l10n-review-20261228'))
from weblate_api import download
en=json.loads(download('f-droid','website','en'));time.sleep(.8)
sv=json.loads(download('f-droid','website','sv'))
fixes={
'permdesc_updatePackagesWithoutUserAction':'Tillåter att innehavaren uppdaterar appen som den tidigare installerade utan att användaren behöver vidta åtgärder',
'permdesc_writeCalendar':'Appen kan lägga till, ta bort eller ändra kalenderhändelser på mobilen. Appen kan skicka meddelanden som ser ut att komma från kalenderns ägare eller ändra händelser utan att meddela ägarna.',
'permdesc_readPhoneState':'Tillåter att appen kommer åt enhetens telefonfunktioner. Med den här behörigheten kan appen fastställa telefonnumret och enhets-ID:n, om ett samtal pågår och vilket nummer samtalet är kopplat till.',
'permdesc_broadcastSticky':'Tillåter att appen skickar kvarliggande sändningar (sticky broadcasts), som finns kvar när sändningen har avslutats. Vid överdriven användning kan mobilen bli långsam eller instabil eftersom den då använder för mycket minne.'
}
po=polib.POFile();po.metadata={'Language':'sv','Content-Type':'text/plain; charset=UTF-8'}
changes=[]
for k,v in fixes.items():
 old=sv['permissions'][k];source=en['permissions'][k]
 assert old!=v
 sv['permissions'][k]=v
 changes.append(dict(key='permissions.'+k,source=source,before=old,after=v))
 po.append(polib.POEntry(msgctxt='permissions.'+k,msgid=source,msgstr=v))
(p/'candidate.json').write_text(json.dumps(sv,ensure_ascii=False,indent=2)+'\n')
(p/'changes.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2)+'\n')
po.save(str(p/'focused.po'))
(p/'text.txt').write_text('\n'.join(fixes.values())+'\n')
