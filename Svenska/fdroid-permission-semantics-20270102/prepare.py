from pathlib import Path
import sys,json,time,polib
p=Path(__file__).parent
sys.path.insert(0,str(p.parent/'local-l10n-review-20261228'))
from weblate_api import download
en=json.loads(download('f-droid','website','en'));time.sleep(.8)
sv=json.loads(download('f-droid','website','sv'))
fixes={
'permdesc_control_incall_experience':'Tillåter att appen visar ett användargränssnitt under pågående samtal.',
'permdesc_getPackageSize':'Tillåter att appen hämtar storleken på sin kod, sina data och sin cache.',
'permdesc_requestIgnoreBatteryOptimizations':'Tillåter att appen ber om tillstånd att undantas från batterioptimering.',
'permdesc_setWallpaperHints':'Tillåter att appen anger önskade mått för systemets bakgrundsbild.',
'permdesc_callCompanionApp':'Tillåter att appen ser och styr pågående samtal på enheten. Detta omfattar bland annat samtalsnummer och samtalens status.',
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
