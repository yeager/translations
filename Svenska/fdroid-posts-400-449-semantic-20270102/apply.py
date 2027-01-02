from pathlib import Path
import polib,json,os,tempfile
p=Path(__file__).parent
dest=p.parent/'fdroid-weblate-po-upload-20270101/website-posts.sv.po'
po=polib.pofile(str(dest))
fix={427: [('ett färgstarkt och enkelt enhetligt gränssnitt', 'ett färgstarkt, enkelt och enhetligt gränssnitt')], 435: [('Den här veckan sammanställdes snabbt av Bubu. Jag har säkert missat en del.', 'Bubu sammanställde veckans nyheter i all hast. Jag har nog missat en del.')], 436: [('rätta reproducerbara byggen för Android', 'åtgärda problem med reproducerbara byggen för Android'), ('som inte blir reproducerbar', 'som inte kan byggas reproducerbart')], 438: [('Enkel tangentbordsväxlare', 'Enkelt verktyg för att byta tangentbord')], 441: [('Den har kallats ett bättre gränssnitt till Play Butik än Play Butik själv.', 'Den har beskrivits som ett bättre gränssnitt till Play Butik än butikens eget.')]}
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
