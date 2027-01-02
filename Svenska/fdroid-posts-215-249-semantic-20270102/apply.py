from pathlib import Path
import polib,json,os,tempfile
p=Path(__file__).parent
dest=p.parent/'fdroid-weblate-po-upload-20270101/website-posts.sv.po'
po=polib.pofile(str(dest))
fix={219: [('egna anpassade avknoppningar', 'egna anpassade förgreningar')], 220: [('FOSS-varianten väntar just nu på granskning av uppströmsprojektet.', 'FOSS-varianten väntar just nu på att granskas av ursprungsprojektets utvecklare.')], 236: [('Följ vart din enhet tar vägen utan att själv bli följd.', 'Följ var din enhet befinner sig utan att behöva följa efter den.')], 245: [('[Nextcloud dev](https://f-droid.org/packages/com.nextcloud.android.beta/) uppdaterades till 20180427, vilket rättade ett irriterande problem där appen kraschade vid varje automatisk uppladdning.', '[Nextcloud dev](https://f-droid.org/packages/com.nextcloud.android.beta/) uppdaterades till 20180427. Uppdateringen rättar ett irriterande problem som fick appen att krascha vid varje automatisk uppladdning.')], 248: [('stöd för instansspecifika gränser för inläggslängd', 'stöd för de särskilda gränser för inläggslängd som vissa instanser har')]}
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
