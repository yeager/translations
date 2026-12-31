from pathlib import Path
import polib,json
d=Path(__file__).parent
p=polib.pofile(str(d.parent/'fdroid-posts-review-265-339-20261231/website-posts.sv.po'))
rules={341: [('wifi', 'Wi-Fi'), ('en händelse för skärmupplåsning', 'en händelse som utlöses när skärmen låses upp')], 347: [('vitmärkta versioner', 'versioner med eget varumärke')], 350: [('sin egen valda klient', 'valfri klient')], 352: [('Du kanske redan har hört det, men för er som inte har det har', 'För den som inte redan har hört det har'), ('Tack för din förståelse, verkligen.', 'Tack för förståelsen.')], 356: [('Bättre', 'Bättre')], 364: [('En enkel visare', 'En resurssnål visare')], 369: [('för ditt Kodi®/XBMC™-mediecenter från din Android™-enhet', 'som låter dig styra ditt Kodi®/XBMC™-mediecenter från din Android™-enhet')], 375: [('hämtat en förhandsversion automatiskt som bara kraschar när databasen öppnas', 'automatiskt hämtat en förhandsversion som kraschar när databasen öppnas')], 385: [('De flesta kommer från kön som våra volontärer arbetar igenom efter', 'De flesta kommer från kön av appar som våra volontärer arbetar sig igenom efter')], 388: [('Vägledda träningsövningar hemma', 'Guidad träning hemma')]}
changes=[];out=polib.POFile();out.metadata=p.metadata
for i,rs in rules.items():
 e=p[i];before=e.msgstr
 for old,new in rs:
  assert old in e.msgstr,(i,old)
  e.msgstr=e.msgstr.replace(old,new)
 if e.msgstr==before:continue
 changes.append(dict(index=i,source=e.msgid,before=before,after=e.msgstr))
 out.append(polib.POEntry(msgctxt=str(i),msgid=e.msgid,msgstr=e.msgstr))
p.save(str(d/'website-posts.sv.po'));out.save(str(d/'catalog.po'))
(d/'changes.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2)+'\n')
(d/'reviewed.json').write_text(json.dumps(list(range(340,390)))+'\n')
(d/'text.txt').write_text('\n'.join(c['after'] for c in changes)+'\n')
