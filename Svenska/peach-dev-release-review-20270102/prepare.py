from pathlib import Path
import sys,json,time,polib
p=Path(__file__).parent
sys.path.insert(0,str(p.parent/'local-l10n-review-20261228'))
from weblate_api import download,session,BASE
fixes={
'test_runner.helpGate':'Kör bara snabbkontrollerna, frontendbygget och enhetstesterna för de aktuella ändringarna. Använd detta för en egenkontroll före push. Ingen formell verifieringspost utfärdas.',
'test_runner.helpResume':'Återuppta en formell verifiering. Även full återanvänder giltiga bevis på slutförda körningar.',
'restart_windows_tray.stillStarting':'; tjänsterna för det nya ikonprogrammet startar fortfarande. Kontrollera status i systemfältet.',
'release_tag.noticeMissing':'{{version}} saknar uppdateringsmeddelande. Skriv först om versionens nya ingångar och automatiska funktioner i src/peach/release_notices.py.',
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
