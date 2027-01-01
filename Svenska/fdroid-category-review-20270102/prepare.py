from pathlib import Path
import sys,json,time,polib
p=Path(__file__).parent
sys.path.insert(0,str(p.parent/'local-l10n-review-20261228'))
from weblate_api import download
en=json.loads(download('f-droid','website','en'));time.sleep(1)
sv=json.loads(download('f-droid','website','sv'))
fixes={
'Finance Manager':'Ekonomihanterare',
'Inventory':'Inventariehantering',
'Note':'Anteckningar',
'Wallpaper':'Bakgrundsbild',
'Local Media Player':'Lokal mediespelare',
'Online Media Player':'Mediespelare för nätet',
'Network Analyzer':'Nätverksanalysator',
'Writing':'Skrivverktyg',
}
po=polib.POFile();po.metadata={'Language':'sv','Content-Type':'text/plain; charset=UTF-8'}
changes=[]
for k,v in fixes.items():
 old=sv['app_categories'][k];source=en['app_categories'][k]
 if old==v:continue
 sv['app_categories'][k]=v
 changes.append(dict(key='app_categories.'+k,source=source,before=old,after=v))
 po.append(polib.POEntry(msgctxt='app_categories.'+k,msgid=source,msgstr=v))
(p/'candidate.json').write_text(json.dumps(sv,ensure_ascii=False,indent=2)+'\n')
(p/'changes.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2)+'\n')
po.save(str(p/'focused.po'))
(p/'text.txt').write_text('\n'.join(e.msgstr for e in po)+'\n')
print('Prepared',len(changes))
