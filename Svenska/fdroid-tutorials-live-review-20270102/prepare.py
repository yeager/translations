from pathlib import Path
import sys,json,time,polib
p=Path(__file__).parent
sys.path.insert(0,str(p.parent/'local-l10n-review-20261228'))
from weblate_api import download
en=json.loads(download('f-droid','website-tutorials','en'));time.sleep(.8)
sv=json.loads(download('f-droid','website-tutorials','sv'))
fixes={
'add_repo.overview.summary': lambda s:s.replace('en samling utvalt innehåll','en samling med utvalt innehåll'),
'taler.intro_2': lambda s:s.replace('den <a href="https://demo.taler.net/">offentliga Taler-demon</a>','den <a href="https://demo.taler.net/">offentliga demon av Taler</a>'),
'swap.step_4': lambda s:s.replace('väljer du apparna du vill dela','väljer du de appar du vill dela'),
'create_repo.download_and_install.steps.step_5': lambda s:s.replace('Klicka sedan på bakåtpilen','När du är klar klickar du på bakåtpilen'),
}
def parent(d,k):
 parts=k.split('.')
 for x in parts[:-1]:d=d[x]
 return d,parts[-1]
po=polib.POFile();po.metadata={'Language':'sv','Content-Type':'text/plain; charset=UTF-8'}
changes=[]
for k,fn in fixes.items():
 d,key=parent(sv,k);e,ek=parent(en,k);old=d[key];new=fn(old)
 if old==new: continue
 d[key]=new;changes.append(dict(key=k,source=e[ek],before=old,after=new))
 po.append(polib.POEntry(msgctxt=k,msgid=e[ek],msgstr=new))
(p/'candidate.json').write_text(json.dumps(sv,ensure_ascii=False,indent=2)+'\n')
(p/'changes.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2)+'\n')
po.save(str(p/'focused.po'))
(p/'text.txt').write_text('\n'.join(c['after'] for c in changes)+'\n')
print('Prepared',len(changes))
