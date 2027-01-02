from pathlib import Path
import polib,json,os,tempfile
p=Path(__file__).parent
dest=p.parent/'fdroid-weblate-po-upload-20270101/website-posts.sv.po'
po=polib.pofile(str(dest))
fix={453: [('Inga nyheter. (Och inga nyheter är goda nyheter.)', 'Inga nyheter. (Inga nyheter är goda nyheter.)')], 464: [('en inställning för var media ska sökas', 'en inställning för var appen ska söka efter mediefiler')], 471: [('gradle 4.8', 'Gradle 4.8'), ('vilket rättar en del byggen', 'vilket får en del byggen att fungera')], 481: [('plattformsberoende bibliotek för arkitekturer som inte används uteslöts', 'bibliotek för arkitekturer som inte används uteslöts')], 488: [('mängder av utförligare appbeskrivningar', 'många utförligare appbeskrivningar')], 494: [('en fullständig eller partiell spegelkopia', 'en fullständig eller delvis kopia')]}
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
