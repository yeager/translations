from pathlib import Path
import polib,json,os,tempfile
p=Path(__file__).parent
dest=p.parent/'fdroid-weblate-po-upload-20270101/website-posts.sv.po'
po=polib.pofile(str(dest))
fix={1807: [('bokföringsformatet Ledger för klartext', 'klartextformatet Ledger för bokföring')], 1809: [('en ny tagen bild', 'en nyss tagen bild')], 1811: [('rättningar av några småfel', 'rättningar av några mindre fel')], 1832: [('den gamla reservmodellen', 'den gamla modellen för reservväxling')], 1840: [('Den fjärde delen av **[@Izzy](https://forum.f-droid.org/u/izzy)**s F-Droid-serie', 'Den fjärde delen av F-Droid-serien av **[@Izzy](https://forum.f-droid.org/u/izzy)**')], 1849: [('en varning om klienter som inte stöder e-postbilagor när händelseinbjudningar skickas', 'en varning när händelseinbjudningar skickas till klienter som inte stöder e-postbilagor')]}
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
