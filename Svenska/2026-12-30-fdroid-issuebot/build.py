from pathlib import Path
import polib,json
p=Path(__file__).parent
a=polib.pofile(str(p.parent/'fdroid-posts-language-pass-20261230/website-posts.sv.po'))
replacements={
2953:[('en källkodsadress','en webbadress till källkoden'),('skannar källkoden och APK-filen efter problem','söker efter problem i källkoden och APK-filen'),('Det har redan gjort människor effektivare i arbetet med att granska appbidrag och ge återkoppling till dem som skickar in dem.','Det har redan effektiviserat arbetet med att granska inskickade appar och ge återkoppling till dem som skickat in dem.')],
2955:[('Grundupplevelsen','Det grundläggande förfarandet'),('RFP:s ärendehanterare användare med mindre teknisk erfarenhet','ärendehanteraren för RFP användare med mindre teknisk erfarenhet'),('Eftersom _issuebot_ är relativt enkel behövde målet vara att hjälpa granskarna att kommunicera med dem som skickar in bidrag.','Eftersom _issuebot_ är relativt enkel var målet att hjälpa granskarna att kommunicera med dem som skickar in bidrag.'),('Så länge de ger en länk','Så länge de skickar med en länk'),('ge användbara granskningar','göra användbara granskningar'),('Den visar också','Den visar också'),('Det finns RFP-ärenden, och apparna som skickas in kan innehålla en mängd tekniska lösningar och programmeringsmiljöer.','RFP-ärendena gäller appar som kan bygga på många olika tekniska lösningar och programmeringsmiljöer.'),('lägger till på varje bidrag','lägger till på varje bidrag'),('en granskare snabbt välja en plattform som de känner till','en granskare snabbt välja bidrag för en plattform som hen känner till'),('De kan också se','Granskaren kan också se'),('krav på proprietära bibliotek eller kända spårningstjänster','att appen kräver proprietära bibliotek eller kända spårningstjänster')],
2957:[('Det säger åt _issuebot_','Det får _issuebot_ att'),('att ignorera ärendet','ignorera ärendet'),('för att låta _issuebot_ köra igen på ett ärende','om _issuebot_ ska granska ärendet igen')],
2959:[('svarar _issuebot_ på ändringar','reagerar _issuebot_ på ändringar'),('Då riktar sig _issuebot_s tekniska inlägg','Då riktar sig de tekniska inläggen från _issuebot_'),('på det sätt som deltagarna förväntar sig i en sådan förfrågan','på det sätt som deltagarna förväntar sig vid en sådan granskning')],
2960:[('Den fick granskning och återkoppling från F-Droids bidragsgivare.','F-Droids bidragsgivare granskade den och gav återkoppling.')],
2962:[('För att hålla _issuebot_s angreppsyta hanterbar lägger den därför inte till etiketter än.','För att begränsa _issuebot_s angreppsyta lägger den därför ännu inte till etiketter.')]
}
changes=[];delta=polib.POFile();delta.metadata=a.metadata
for i,pairs in replacements.items():
 e=a[i];before=e.msgstr
 for old,new in pairs:
  assert old in e.msgstr,(i,old)
  e.msgstr=e.msgstr.replace(old,new)
 if e.msgstr==before:continue
 changes.append(dict(index=i,source=e.msgid,before=before,after=e.msgstr))
 delta.append(polib.POEntry(msgctxt=str(i),msgid=e.msgid,msgstr=e.msgstr))
a.save(str(p/'website-posts.sv.po'));delta.save(str(p/'review.po'))
(p/'changes.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2)+'\n')
(p/'text.txt').write_text('\n'.join(e.msgstr for e in delta)+'\n')
