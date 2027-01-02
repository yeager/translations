from pathlib import Path
import polib,json,os,tempfile
p=Path(__file__).parent
dest=p.parent/'fdroid-weblate-po-upload-20270101/website-posts.sv.po'
po=polib.pofile(str(dest))
fix={1753: [('resehandboken Wikivoyage', 'resehandboken Wikivoyage för Europa')], 1760: [('fullt offlinestöd för hela artiklar med bilder', 'fullständigt offlinestöd för artiklar i fulltext med bilder')], 1765: [('navigeringsrad med skärmknappar', 'navigeringsfält med skärmknappar')], 1769: [('_också_ stöd för Android ända tillbaka till 4.0', '_dessutom_ stöd för Android ända tillbaka till 4.0')], 1771: [('en anpassningsbar ikon', 'en adaptiv ikon')], 1772: [('ett AMOLED-nattema', 'ett nattema för AMOLED-skärmar')], 1774: [('en snabbknapp för att ta bort inlägg för Pleromas administratörer och moderatorer', 'en snabbknapp som låter Pleromas administratörer och moderatorer ta bort inlägg')], 1778: [('I det här numret finns den första alfaversionen av android-rebuilds, F-Droids prestanda och Izzys ärendesortering.', 'I det här numret skriver vi om den första alfaversionen av android-rebuilds, F-Droids prestanda och Izzys ärendesortering.')], 1781: [('en ombyggnad av alla Android SDK-komponenter som fri programvara', 'en version av alla komponenter i Android SDK som har byggts från fri programvara')], 1788: [('Nätterna (kl. 1–7 tysk tid) fungerar ganska bra', 'Svarstiderna är ganska bra på nätterna (kl. 1–7 tysk tid)')], 1792: [('Webbplatssökningen uppdaterad', 'Webbplatssökningen har uppdaterats')], 1797: [('En VNC-visare som strävar efter att vara lättanvänd och snabb', 'En VNC-visare med målet att vara lättanvänd och snabb')], 1799: [('dina sviter på Snapchat', 'dina pågående Snapchat-sviter')]}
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
