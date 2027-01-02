from pathlib import Path
import polib,json,os,tempfile
p=Path(__file__).parent
dest=p.parent/'fdroid-weblate-po-upload-20270101/website-posts.sv.po'
po=polib.pofile(str(dest))
fix={170: [('Det här är en bra introduktion för nya användare som vill få en inblick i hur appar blir till, från källkodsförråd till deras Android-enheter.', 'Det här är en bra introduktion som ger nya användare en inblick i hur appar blir till, från källkodsförrådet till deras Android-enheter.')], 174: [('ett mycket mer fullständigt index', 'ett betydligt mer komplett index')], 189: [('Sprid därför ordet och', 'Berätta därför gärna om det och')], 193: [('som i sin tur lånade idén från', 'som i sin tur stal idén från')], 197: [('Det bör åtgärdas av androguard', 'Problemet bör rättas i androguard')], 200: [('kan låta Okända källor vara avstängt', 'kan låta inställningen Okända källor vara avstängd'), ('namn som visas tomma', 'tomma namn')]}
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
