from pathlib import Path
import polib,json,os,tempfile
p=Path(__file__).parent
dest=p.parent/'fdroid-weblate-po-upload-20270101/website-posts.sv.po'
po=polib.pofile(str(dest))
fix={261: [('tills vi tillförlitligt kan bygga den automatiskt när den uppdateras', 'tills vi kan bygga den automatiskt och tillförlitligt när den uppdateras')], 274: [('kan avinstallera dem efter uppdateringen', 'kan utan risk avinstallera dem efter uppdateringen')], 275: [('en åtgärd för att radera', 'en raderingsåtgärd')], 279: [('Bland annat förbättrades också kompassen.', 'Även kompassen förbättrades.')], 291: [('Den hittade inget, men för ytterligare 1,5 minuters byggtid är den ändå bra att ha.', 'Den hittade inget, men är ändå bra att ha trots att bygget tar 1,5 minut längre.')]}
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
