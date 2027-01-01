from pathlib import Path
import sys,json,time,polib
p=Path(__file__).parent
sys.path.insert(0,str(p.parent/'local-l10n-review-20261228'))
from weblate_api import download
en=json.loads(download('f-droid','website','en'));time.sleep(1)
sv=json.loads(download('f-droid','website','sv'))
fixes={
'permlab_sdcardRead':'läsa innehållet i ditt delade lagringsutrymme',
'permlab_sdcardWrite':'ändra eller ta bort innehåll i ditt delade lagringsutrymme',
'permlab_writeCalendar':'lägga till eller ändra kalenderhändelser och skicka e-post till gäster utan ägarnas vetskap',
'permlab_preferredPaymentInfo':'Information om föredragen NFC-betalningstjänst',
'permlab_startForegroundServicesFromBackground':'Starta förgrundstjänster från bakgrunden',
'permlab_readVisualUserSelect':'läsa bild- och videofiler som användaren valt i den delade lagringen',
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
for c in changes:print(c['source'],'|',c['before'],'→',c['after'])
