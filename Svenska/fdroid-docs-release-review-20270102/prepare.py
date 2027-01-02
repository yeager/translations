from pathlib import Path
import polib,json
p=Path(__file__).parent
po=polib.pofile(str(p.parent/'fdroid-weblate-po-upload-20270101/website-docs.sv.po'))
replacements={
1806:[('hamnar i _config.yml_','anges i _config.yml_')],
1809:[('på samma dator som du kopierar APK-filer till och kör `fdroid update` på','på den dator dit du kopierar APK-filerna och där du kör `fdroid update`')],
1811:[('_Version Code_::','_Version Code_:')],
1852:[('hittas på standardplatsen','finns på standardplatsen')],
1905:[('förkompilerade bibliotek eller binärblock','förkompilerade bibliotek eller andra binära datablock')],
1910:[('taggar i versionshanteringen eller versionsinformation','taggar i versionshanteringen och/eller versionsinformation')],
1913:[('än körarna kan erbjuda','än CI-körarna kan erbjuda')],
1943:[('Uppgifter som berör den personliga integriteten maskeras.','Integritetskänsliga uppgifter maskeras.')],
1979:[('i metadata uppdateras','i metadatafilerna uppdateras')],
1980:[('begränsa behandlingen till en viss app','köra kontrollen för en viss app')],
1995:[('utgåvekanaler','utgivningskanaler'),('följer här stegen i korthet','följer här stegen i korthet:')],
2011:[('efter anpassade filversioner','efter anpassade versioner av filerna')],
2026:[('Vi rekommenderar att du skickar med både JSON- och XML-filen så snart som möjligt. Skicka med båda tills F-Droid 2.0 har stabiliserats.','Vi rekommenderar att du börjar skicka med både JSON- och XML-filen så snart som möjligt och fortsätter tills F-Droid 2.0 har stabiliserats.')],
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
