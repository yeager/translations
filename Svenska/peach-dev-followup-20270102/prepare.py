from pathlib import Path
import sys,json,time,polib
p=Path(__file__).parent
sys.path.insert(0,str(p.parent/'local-l10n-review-20261228'))
from weblate_api import download,session,BASE
fixes={
'harvest_social_avatars.xNameMissed':'X @{{handle}}: sidan matchar inget namn i namnserien. Resultatet från det här steget används inte.',
'harvest_social_avatars.hashMismatch':'Det cachade objektets hash matchar inte hashen i urvalsposten. Installationen avbryts.',
'localize_studio_names.depthHelp':'Prova högst så här många koder per prefix för att hitta ett alternativ när svaret är HTTP 404.',
'localize_studio_names.noJavCodes':'Inga JAV-koder i databasen. Hoppar därför över kodsystemet.',
'sign_release.privateKeyMissing':'Källkoden innehåller redan publika nycklar för utgåvor. Utgåvan kan inte skapas utan den privata signeringsnyckeln.',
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
