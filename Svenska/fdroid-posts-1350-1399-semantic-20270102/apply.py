from pathlib import Path
import polib,json,os,tempfile
p=Path(__file__).parent
dest=p.parent/'fdroid-weblate-po-upload-20270101/website-posts.sv.po'
po=polib.pofile(str(dest))
fix={1352: [('en ekonomihanterare som du själv kan vara värd för', 'ett ekonomihanteringssystem som du själv kan drifta')], 1357: [('byta plats på platserna', 'växla start- och målpunkt')], 1361: [('inmatningen av hem- och arbetsplats i mörkt tema', 'inmatningen av hem- och arbetsplats i det mörka temat')], 1364: [('automatiskt offlineläge när internet saknas', 'automatisk växling till offlineläge när internet saknas')], 1365: [('med följande ändringar', 'med följande ändringar:')], 1370: [('kort och långt CID', 'kort och långt cell-ID')], 1376: [('märkte genast upp en ny utgåva', 'skapade genast en tagg för en ny utgåva')], 1382: [('I det här numret finns Planet F-Droid på plats, vi efterlyser bidrag till Planet F-Droid och den första artikeln i Izzys F-Droid-serie finns på engelska.', 'I det här numret berättar vi om den nya Planet F-Droid, efterlyser bidrag till den och presenterar den första artikeln i Izzys F-Droid-serie på engelska.')], 1386: [('planetens [regler för inkludering]', 'Planet F-Droids [regler för att lägga till bloggar]')], 1392: [('Återge rörelser (deltan)', 'Registrera rörelser (förändringar)')], 1395: [('är en federerad (ActivityPub) plattform', 'är en federerad plattform (ActivityPub)')], 1396: [('avbildningar av nycklar på värden', 'nyckel–värdepar')], 1399: [('schemalägga vidaredelningar', 'schemalägga delningar av inlägg')]}
changes=[];focus=polib.POFile();focus.metadata={'Language':'sv','Content-Type':'text/plain; charset=UTF-8'}
for i,repls in fix.items():
 e=po[i];old=e.msgstr
 for a,b in repls:
  assert a in e.msgstr,(i,a)
  e.msgstr=e.msgstr.replace(a,b)
 changes.append(dict(index=i,source=e.msgid,context=e.msgctxt,before=old,after=e.msgstr))
 focus.append(polib.POEntry(msgid=e.msgid,msgstr=e.msgstr,msgctxt=e.msgctxt))
fd,tmp=tempfile.mkstemp(dir=dest.parent)
with os.fdopen(fd,'w') as f:f.write(str(po))
os.chmod(tmp,dest.stat().st_mode & 0o777);os.replace(tmp,dest)
(p/'changes.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2)+'\n')
focus.save(str(p/'focused.po'))
(p/'text.txt').write_text('\n'.join(c['after'] for c in changes)+'\n')
