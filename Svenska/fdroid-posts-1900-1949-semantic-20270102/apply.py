from pathlib import Path
import polib,json,os,tempfile
p=Path(__file__).parent
dest=p.parent/'fdroid-weblate-po-upload-20270101/website-posts.sv.po'
po=polib.pofile(str(dest))
fix={1904: [('översättningar av appbeskrivningar', 'översättning av appsammanfattningar')], 1907: [('under en helt fri licens med öppen källkod', 'under en helt fri licens för öppen källkod')], 1909: [('lades följande språk till', 'lades följande språk till:')], 1923: [('i en ny uppgift', 'i en ny Android-uppgift')], 1924: [('ChameleonOS funktion för identikoner för kontakter', 'funktionen för kontaktidentikoner i ChameleonOS')], 1925: [('med Material-design', 'med Material Design')], 1931: [('Fjärrstyrning och information för din Nissan Leaf', 'Fjärrstyrning av och information om din Nissan Leaf')], 1936: [('en gemensam budgethanterare', 'en budgethanterare för flera användare')], 1939: [('för operativsystem i version 4.x', 'för Android 4.x')], 1941: [('för instrumentpanelen för Pi-hole®', 'för att visa instrumentpanelen i Pi-hole®')], 1945: [('en ny Markdown-redigerare för realtidsredigering', 'en ny Markdown-redigerare som arbetar i realtid')], 1949: [('hälften så stor som hos storasyskonet', 'hälften så stor som den hos storasyskonet')]}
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
