from pathlib import Path
import polib,json,os,tempfile
p=Path(__file__).parent
dest=p.parent/'fdroid-weblate-po-upload-20270101/website-posts.sv.po'
po=polib.pofile(str(dest))
fix={1600: [('Ett enkelt logiskt brädspel', 'Ett enkelt brädspel med logiska utmaningar')], 1605: [('precis som DAVdroid bytte namn till DAVx⁵', 'i likhet med DAVx⁵, som tidigare hette DAVdroid')], 1606: [('med följande nyheter', 'med följande nyheter:')], 1615: [('videohämtningar', 'möjlighet att hämta videor')], 1622: [('ett nytt TWIF!', 'ett nytt TWIF-nummer!')], 1624: [('**[@Bubu](https://forum.f-droid.org/u/Bubu)** rapporterar', '**[@Bubu](https://forum.f-droid.org/u/Bubu)** rapporterar:')], 1625: [('webbgränssnitt -->', 'webbgränssnitt →')], 1627: [('ungefär varannan dag', 'ungefär vartannat dygn')], 1629: [('lite [GDPR](https://en.wikipedia.org/wiki/General_Data_Protection_Regulation)-material', 'vissa tillägg om [GDPR](https://en.wikipedia.org/wiki/General_Data_Protection_Regulation)')], 1631: [('misslyckade ombyggen av F-Droids byggservrar', 'misslyckade försök att bygga om F-Droids byggservrar')], 1632: [('Lärdomar', 'Lärdomar:')]}
fix.update({1645:[('Filhanterare med bläddring som root.','Filhanterare med stöd för att bläddra med rootbehörighet.')],1647:[('med Material-design','med Material Design')]})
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
