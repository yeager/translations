import pathlib,polib
root=pathlib.Path(__file__).parent
pairs="""Build|Bygg
Price:|Pris:
Evolve|Utvecklas
morph points|utvecklingspoäng
Choose your starting form:|Välj din startform
Dretch|Dretch
Granger|Granger
Back to team selection|Tillbaka till lagvalet
You have been banned|Du har blivit avstängd
Banned by:|Avstängd av:
Duration:|Varaktighet:
Reason:|Orsak:
Close|Stäng
Call a vote for a draw|Utlys en omröstning om oavgjort
Reason|Orsak
Call vote|Utlys omröstning
Fill with bots|Fyll på med bottar
How many players (users and bots) should teams have?|Hur många spelare (användare och bottar) ska lagen ha?
Both teams|Båda lagen
Aliens|Utomjordingar
Humans|Människor
Team|Lag
Amount|Antal
Change map|Byt karta
Vote: change nextmap|Omröstning: ändra nästa karta
Vote: set current map|Omröstning: välj aktuell karta
Set current map (host)|Välj aktuell karta (värd)
Method|Metod
Map|Karta
Perform action|Utför åtgärd
Error!|Fel!
Ok|OK
Gameplay Guide|Spelguide
Welcome|Välkommen
Income &amp; evolution|Inkomster och utveckling
Powering buildables|Energiförsörjning av byggnader
Mining structures|Gruvbyggnader
Stages &amp; Momentum|Stadier och momentum
Wildfire|Brandspridning
Under attack|Under attack
Healing|Läkning
Wallwalking|Väggklättring
Since Tremulous|Sedan Tremulous
Game|Spel
Life|Hälsa
fps|bilder/s
ms|ms
build points|byggpoäng
Credits|Krediter
Weapons|Vapen
TAB|TAB
Range:|Räckvidd:
Damage:|Skada:
Fire Rate:|Eldhastighet:
Upgrades|Uppgraderingar
Choose your starting equipment:|Välj din startutrustning
Dretches are a stealthy attack form, and grangers are the alien construction form.|Dretch är en smygande anfallsform och granger är utomjordingarnas byggform.
In this section you will find a summary of major gameplay elements to know to become a successful player.|Här finns en sammanfattning av de viktigaste spelmomenten för dig som vill bli en framgångsrik spelare.
More can be found on our website and other community places!|Mer information finns på vår webbplats och i andra delar av gemenskapen!
Chat with players and developers on Libera.Chat IRC, Matrix or Discord: <web dest="chat" />|Chatta med spelare och utvecklare på Libera.Chat IRC, Matrix eller Discord: <web dest="chat" />
Discuss news in the forums: <web dest="forums" />|Diskutera nyheter i forumen: <web dest="forums" />
Discover more about the game in the wiki: <web dest="wiki" />|Läs mer om spelet på wikin: <web dest="wiki" />
Please report bugs on: <web dest="bugs" />|Rapportera gärna fel här: <web dest="bugs" />"""
mapping=dict(x.split('|',1) for x in pairs.splitlines())
po=polib.pofile(str(root/'original/unvanquished/en.po'))
for e in po:
 if e.msgid in mapping:
  e.msgstr=mapping[e.msgid]
  if e.msgid_plural:raise ValueError(e.msgid)
 else:
  e.msgstr=''
  e.msgstr_plural={0:'',1:''} if e.msgid_plural else {}
po.metadata.update({'Language':'sv','Language-Team':'Swedish','Plural-Forms':'nplurals=2; plural=(n != 1);'})
(root/'reviewed').mkdir(exist_ok=True)
po.save(str(root/'reviewed/unvanquished.sv.partial.po'))
print(len(mapping),sum(bool(e.msgstr) for e in po))
