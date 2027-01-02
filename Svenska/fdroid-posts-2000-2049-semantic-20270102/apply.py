from pathlib import Path
import polib,json,os,tempfile
p=Path(__file__).parent
dest=p.parent/'fdroid-weblate-po-upload-20270101/website-posts.sv.po'
po=polib.pofile(str(dest))
fix={2003: [('Det här är ett verktyg för F-Droid-gemenskapen som uppmuntrar apputvecklare att lägga extra arbete på att förklara vad appen gör för potentiella användare.', 'Syftet är att ge F-Droid-gemenskapen ett sätt att uppmuntra apputvecklare att lägga extra arbete på att förklara vad appen gör för potentiella användare.')], 2004: [('på fliken Senaste', 'på fliken Senaste:')], 2009: [('En post för Vad är nytt för minst en utgåva', 'En post under ”Vad är nytt” för minst en utgåva')], 2011: [('Minst en av ovanstående delar översatt', 'Minst en av delarna ovan översatt')], 2017: [('det är nästan redo för vem som helst att köra synkroniseringen', 'synkroniseringen är snart redo att köras av vem som helst')], 2018: [('inkludera senaste fdroidserver', 'inkludera den senaste versionen av fdroidserver')], 2026: [('den första förberedelsen inför synkronisering', 'de första förberedelserna inför synkronisering')], 2028: [('med färger som automatiskt anpassar tangentbordets färger efter den aktuella appen', 'med adaptiva färger som automatiskt anpassar tangentbordets färger efter den aktuella appen')], 2030: [('schematsystemet Untis', 'schemaläggningssystemet Untis'), ('fokuserar på inloggningsknappen', 'flyttar fokus till inloggningsknappen')], 2031: [('aggressiv systemtematisering', 'aggressiv ändring av systemets tema')], 2033: [('ett alternativ för tjänstens tidsgräns', 'ett alternativ för att ställa in tjänstens tidsgräns')], 2034: [('mappen för dagliga säkerhetskopior', 'mappen för dagliga säkerhetskopieringar')], 2042: [('Funktioner', 'Funktioner:')]}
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
