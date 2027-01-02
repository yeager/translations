from pathlib import Path
import polib,json
p=Path(__file__).parent
po=polib.pofile(str(p.parent/'fdroid-weblate-po-upload-20270101/website-posts.sv.po'))
replacements={
562:[('Även om felet som förstörde publiceringssteget för alla appar har rättats blev Öffi och Briar fortfarande inte publicerade','Trots att felet som förstörde publiceringssteget för alla appar hade rättats hade Öffi och Briar fortfarande inte publicerats')],
569:[('mjukt spelande','följsamt spelflyt')],
572:[('rättar KVV-nätverket','rättar stödet för KVV-nätverket')],
583:[('Nu är designerna klara','Nu är motiven klara')],
588:[('en ommärkt version','en version med nytt namn')],
593:[('en kraschfix','en rättning av en krasch')],
598:[('synkronisera Nextcloud-kalendern och kontakter till sina Android-telefoner','synkronisera sin Nextcloud-kalender och sina kontakter till sina Android-telefoner'),('lägre minnes-, batteri- och nätverksförbrukning','mindre minnes- och batteriförbrukning samt kortare tid i nätverket')],

}
changes=[]
f=polib.POFile();f.metadata={'Language':'sv','Content-Type':'text/plain; charset=UTF-8'}
for i,rs in replacements.items():
 e=po[i]; before=e.msgstr
 for a,b in rs:
  assert a in e.msgstr,(i,a)
  e.msgstr=e.msgstr.replace(a,b)
 changes.append(dict(source=e.msgid,context=e.msgctxt,before=before,after=e.msgstr))
 f.append(polib.POEntry(msgid=e.msgid,msgstr=e.msgstr,msgctxt=e.msgctxt))
f.save(str(p/'focused.po'))
(p/'changes.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2)+'\n')
(p/'text.txt').write_text('\n'.join(c['after'] for c in changes)+'\n')
