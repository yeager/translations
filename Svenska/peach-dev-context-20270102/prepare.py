from pathlib import Path
import sys,json,time,polib
p=Path(__file__).parent
sys.path.insert(0,str(p.parent/'local-l10n-review-20261228'))
from weblate_api import download,session,BASE
fixes={
'run_performer_profiles.stopped':'{{count}} profiler i följd kunde inte hämtas. Stoppar eftersom webbplatsen troligen har en paus mellan anropen eller nätverksanslutningen bröts. Kör samma kommando senare för att fortsätta.',
'apply_metadata_tags.applyHelp':'Skriv till databasen. Som standard räknas bara posterna.',
'audit_performer_portraits.notJav':'Videon saknar JAV-kod. Gfriends är ett JAV-galleri, så en annan källa behövs.',
'apply_studio_name_localization.description':'Återställ de japanska originalnamnen för varumärken som markerats med 改名 (Byt namn) i granskningsfilen.',
}

def parent(d,k):
 a=k.split('.')
 for x in a[:-1]:d=d[x]
 return d,a[-1]
r=session.get(BASE+'/api/translations/peach/dev/sv/file/',params={'format':'po'},timeout=90);r.raise_for_status()
entries={e.msgctxt:e for e in polib.pofile(r.text) if e.msgctxt}
time.sleep(1)
live=json.loads(download('peach','dev'))
rows=[];po=polib.POFile();po.metadata={'Language':'sv','Content-Type':'text/plain; charset=UTF-8'}
for k,v in fixes.items():
 d,key=parent(live,k);e=entries[k]
 assert not e.fuzzy and e.msgstr==d[key] and e.msgstr!=v
 rows.append(dict(component='dev',key=k,source=e.msgid,before=d[key],after=v))
 po.append(polib.POEntry(msgctxt=k,msgid=e.msgid,msgstr=v))
(p/'changes.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
po.save(str(p/'focused.po'))
(p/'text.txt').write_text('\n'.join(r['after'] for r in rows)+'\n')
print('Prepared',len(rows))
