from pathlib import Path
import polib,json,os,tempfile
p=Path(__file__).parent
dest=p.parent/'fdroid-weblate-po-upload-20270101/website-posts.sv.po'
po=polib.pofile(str(dest))
fix={1653: [('för en långsam dag', 'för en lugn dag')], 1665: [('styra NSFW-markering för PeerTube-videor', 'att hantera NSFW-markeringar för PeerTube-videor')], 1666: [('neddragning för att uppdatera', 'möjlighet att dra nedåt för att uppdatera')], 1667: [('en lärplattform för barn', 'en plattform för barns lärande'), ('visa en hjälphandledning på startskärmen', 'visa en introduktion till hjälpen på startskärmen')], 1672: [('den tredje reproducerbara appen', 'den tredje appen med reproducerbara byggen')], 1673: [('AndroDNS är den tredje reproducerbara appen', 'AndroDNS är den tredje appen med reproducerbara byggen')], 1679: [('den tredje [reproducerbara](https://reproducible-builds.org) appen', 'den tredje appen med [reproducerbara byggen](https://reproducible-builds.org)')], 1681: [('Minimalistisk visare', 'Minimalistisk dokumentvisare')], 1693: [('karta för vandringen', 'karta för din vandring')], 1696: [('i ren Material-design', 'med renodlad Material Design')], 1697: [('lösenordsinmatning med standardgränssnittet', 'inmatning av lösenord med standardgränssnittet')], 1699: [('tilldelning till fältelement efter index och visning av hela fält utan index', 'tilldelning till arrayelement efter index och visning av hela arrayer utan index')]}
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
