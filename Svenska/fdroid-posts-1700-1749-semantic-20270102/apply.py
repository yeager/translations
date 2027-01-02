from pathlib import Path
import polib,json,os,tempfile
p=Path(__file__).parent
dest=p.parent/'fdroid-weblate-po-upload-20270101/website-posts.sv.po'
po=polib.pofile(str(dest))
fix={1700: [('”Inte spelade på sistone”', '”Inte spelat på sistone”')], 1703: [('en ny artikelvy i helskärm', 'en ny artikelvy i helskärmsläge')], 1706: [('intervallfilmning i 120x och 240x hastighet', 'intervallfilmning med 120 och 240 gångers hastighet')], 1713: [('I det här numret behövs hjälp med Debian Android Tools och ett maraton för paketeringsförfrågningar.', 'I det här numret efterlyser vi hjälp med Debian Android Tools och berättar om ett maraton för paketeringsförfrågningar.')], 1715: [('i serien Debian Android Tools', 'i paketuppsättningen Debian Android Tools')], 1718: [('[soft freeze]', '[mjuk frysning (soft freeze)]')], 1722: [('Poängtavla och räknare för dartmatcher i verkligheten', 'Poängtavla och räknare för fysiska dartmatcher')], 1725: [('med minneskort', 'med övningskort')], 1733: [('med valda intervall', 'med valfritt intervall')]}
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
