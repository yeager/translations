from pathlib import Path
import sys,json,time,polib
p=Path(__file__).parent
sys.path.insert(0,str(p.parent/'local-l10n-review-20261228'))
from weblate_api import download,session,BASE
fixes={
'errors.downloadRpc.noBitTorrent':'BitTorrent är inte aktiverat i den här aria2-instansen.',
'errors.nasDirectories.outsideRoots':'Det går bara att bläddra i de mediekataloger som har konfigurerats som monteringspunkter. Ange sökvägen till en ny monteringspunkt i fältet för mediekatalog.',
'labels.desktopStartup.trayMissing':'Startprogrammet för appen i systemfältet hittades inte på enheten.',
'labels.feedFollowup.cover.scrapeFailed':'Metadata kunde inte hämtas. Försöker hämta både metadata och omslag igen vid nästa försök.',
'labels.metadataCreatorAttributions.verifiedStudio':'En offentlig utgivningskälla bekräftar att det är en etikett. Videorna tillskrivs inget personligt konto.',
}

def parent(d,k):
 a=k.split('.')
 for x in a[:-1]:d=d[x]
 return d,a[-1]
r=session.get(BASE+'/api/translations/peach/server/sv/file/',params={'format':'po'},timeout=90);r.raise_for_status()
entries={e.msgctxt:e for e in polib.pofile(r.text) if e.msgctxt}
time.sleep(1)
live=json.loads(download('peach','server'))
rows=[];po=polib.POFile();po.metadata={'Language':'sv','Content-Type':'text/plain; charset=UTF-8'}
for k,v in fixes.items():
 d,key=parent(live,k);e=entries[k]
 assert not e.fuzzy and e.msgstr==d[key] and e.msgstr!=v
 rows.append(dict(component='server',key=k,source=e.msgid,before=d[key],after=v))
 po.append(polib.POEntry(msgctxt=k,msgid=e.msgid,msgstr=v))
(p/'changes.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
po.save(str(p/'focused.po'))
(p/'text.txt').write_text('\n'.join(r['after'] for r in rows)+'\n')
print('Prepared',len(rows))
