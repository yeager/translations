from pathlib import Path
import polib,json,os,tempfile
p=Path(__file__).parent
dest=p.parent/'fdroid-weblate-po-upload-20270101/website-posts.sv.po'
po=polib.pofile(str(dest))
fix={2101: [('bidragsgivare med expertkunskaper om vissa språk och hur de bör översättas kontroll över översättningarna', 'bidragsgivare med expertkunskaper om olika språk möjlighet att styra översättningarna')], 2102: [('så att tillräckligt många kan ta över om något händer', 'så att vår ”bussfaktor” förblir tillräckligt hög och tillräckligt många kan ta över om något händer')], 2104: [('Jag sköter det just nu men skulle gärna se fler underhållare där.', 'Jag sköter det just nu men skulle gärna se fler underhållare där så att fler kan ta över vid behov.')], 2119: [('utvecklarens egen signatur från deras APK-filer', 'utvecklarens egen signatur från de APK-filer som utvecklaren byggt')], 2122: [('som del av Debian', 'som en del av Debian')], 2135: [('Våra dagliga liv är beroende av', 'Vår vardag är beroende av')], 2137: [('gå med oss och börja bidra', 'ansluta sig till oss och börja bidra')], 2141: [('funktionerna är i alfa', 'funktionerna är i alfastadiet')]}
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
