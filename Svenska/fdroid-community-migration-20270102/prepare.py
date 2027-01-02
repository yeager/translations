from pathlib import Path
import polib,json
p=Path(__file__).parent
po=polib.pofile(str(p.parent/'fdroid-weblate-po-upload-20270101/website-posts.sv.po'))
replacements={
'One central idea has always been':'En grundläggande idé har alltid varit att ett bra system för mätvärden för F-Droid **aldrig** ska innehålla personidentifierande uppgifter (PII) som telefonnummer, IP-adresser, MAC-adresser, SSID, IMSI, IMEI, användarkonton och så vidare. Ytterligare datainsamling måste också kräva att användaren aktivt väljer att delta, till exempel när klientprogramvara rapporterar uppgifter.',
}
changes=[]
for prefix,new in replacements.items():
 matches=[e for e in po if e.msgid.startswith(prefix)]
 assert len(matches)==1
 e=matches[0]
 changes.append(dict(source=e.msgid,context=e.msgctxt,before=e.msgstr,after=new))
 e.msgstr=new
e=next(e for e in po if e.msgid.startswith('If you are currently in #fdroid or #fdroid-dev on freenode'))
new=e.msgstr.replace('#froid-dev på OFTC','#fdroid-dev på OFTC').replace('finns i #fdroid','deltar i #fdroid')
changes.append(dict(source=e.msgid,context=e.msgctxt,before=e.msgstr,after=new));e.msgstr=new
e=next(e for e in po if e.msgid.startswith('As of 2021-06-13 both #fdroid'))
new=e.msgstr.replace('sammankopplade med motsvarande Matrix-rum','bryggade till motsvarande Matrix-rum').replace('lät oss koppla ett stort rum','lät oss brygga ett stort rum')
changes.append(dict(source=e.msgid,context=e.msgctxt,before=e.msgstr,after=new));e.msgstr=new
po.save(str(p/'candidate.po'))
f=polib.POFile();f.metadata={'Language':'sv','Content-Type':'text/plain; charset=UTF-8'}
for c in changes:f.append(polib.POEntry(msgid=c['source'],msgstr=c['after']))
f.save(str(p/'focused.po'))
(p/'changes.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2)+'\n')
(p/'text.txt').write_text('\n'.join(c['after'] for c in changes)+'\n')
