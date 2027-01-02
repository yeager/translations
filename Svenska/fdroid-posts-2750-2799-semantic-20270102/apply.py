from pathlib import Path
import polib,json,os,tempfile
p=Path(__file__).parent
dest=p.parent/'fdroid-weblate-po-upload-20270101/website-posts.sv.po'
po=polib.pofile(str(dest))
fix={2753: [('delade APK-filer', 'uppdelade APK-filer')], 2755: [('De tog ordentliga steg mot att bygga', 'De kom en bra bit på väg mot att bygga'), ('med alla krav för _buildserver_', 'med allt som krävs för _buildserver_')], 2757: [('är arbetskrävande och felbenäget', 'kräver mycket arbete och är förenat med risk för fel')], 2761: [('för att betala människors arbetstid för forskning, utveckling och integration', 'för att täcka arbetstiden för forskning, utveckling och integration')], 2786: [('måste falla tillbaka på mindre effektiva, regelbundna förfrågningar eller saknar helt stöd för aviseringar', 'måste använda mindre effektiv regelbunden avfrågning eller saknar helt stöd för aviseringar')], 2791: [('Länk till [bilderna]', 'Länk till [presentationsbilderna]')]}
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
