import polib,json
from pathlib import Path
p=Path(__file__).resolve().parent
a=polib.pofile(str(p/'base.po'))
replacements={
 915:'**[Custom Search](https://f-droid.org/packages/tyagi.shubham.customsearch/)**: En enkel sökapp för Google som använder avancerade sökoperatorer.',
 2038:'**[Simple sms remote](https://f-droid.org/packages/tranquvis.simplesmsremote/)** låter dig fjärrstyra en telefon via sms. [Uppdateringen](https://github.com/tranquvis/SimpleSmsRemote/releases) till 1.3.0 innehåller en ny modul för ljudinspelning, en ny logotyp och förbättrade aviseringar.',
 2064:'**[MIFARE Classic Tool](https://f-droid.org/packages/de.syss.MifareClassicTool/)** [uppdaterades](https://github.com/ikarus23/MifareClassicTool/raw/HEAD/CHANGELOG.txt) till 2.2.6. Det går nu att stänga av automatisk körning när en tagg upptäcks. Några fel med enbart nollor i nycklarna rättades och PayPal-länkarna togs bort för att följa Googles betalningspolicyer. (Se ovan.)',
 4807:'Precis som tidigare stora F-Droid-utgåvor markerar version 2.0 början på nästa kapitel i ett pågående arbete.',
}
replacements[3633]=a[3633].msgstr.replace('`unattended-upgrades` (https://wiki.debian.org/UnattendedUpgrades)', '[`unattended-upgrades`](https://wiki.debian.org/UnattendedUpgrades)')
replacements[3832]=a[3832].msgstr.replace('finns tillägg som Homebrew för macOS','finns separata pakethanterare, till exempel Homebrew för macOS')
replacements[4217]=a[4217].msgstr.replace('arbetar till och med med liknande lagar','arbetar dessutom med liknande lagar')
replacements[4871]=a[4871].msgstr.replace('inkluderingspolicyn','policyn för vilka appar som tas med')
replacements[4879]=a[4879].msgstr.replace('köra direktinstallerade appar','köra appar som installerats från andra källor')
replacements[4884]=a[4884].msgstr.replace('visa sina vänner på universiteten F-Droid och vad det kan göra','visa F-Droid för sina vänner på universiteten och berätta vad det kan göra')
replacements[4886]=a[4886].msgstr.replace('med tillförsikt','med säkerhet')
changes=[]
for i,new in replacements.items():
 e=a[i]
 assert new and new!=e.msgstr,(i,new)
 changes.append({'index':i,'source':e.msgid,'before':e.msgstr,'after':new})
 e.msgstr=new;e.flags=[f for f in e.flags if f!='fuzzy']
a.save(str(p/'website-posts.sv.po'))
(p/'changes.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2)+'\n')
(p/'text.txt').write_text('\n'.join(e.msgstr for e in a)+'\n')
