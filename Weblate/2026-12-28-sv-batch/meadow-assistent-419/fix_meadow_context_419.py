import polib,json
from icu_structure import structure
p=polib.pofile('meadow-format-checked-fuzzy.po')
src=polib.pofile('live-sources/meadowboard/web/source.po')
js=json.load(open('meadow-sv-current-draft.json'))
assert len(p)==len(src)==len(js)
assert all(a.msgid==b.msgid for a,b in zip(p,src))
assert all(js[b.msgctxt]==a.msgstr for a,b in zip(p,src))
changes={
739:'Börjar {day}.',769:'Börjar den',1251:'Börjar den',1676:'Börjar',
1427:'Appar utökar arbetsytan med egna vyer, fält och verktyg. Ägare och administratörer installerar dem och bestämmer vad varje app får göra.',
1491:'Appens vyer, fält och verktyg försvinner direkt och appen loggas ut. Tidigare ändringar och kommentarer finns kvar. Du kan installera appen igen senare.',
1739:'{count, plural, one {Visa # ytterligare detalj} other {Visa # ytterligare detaljer}}',
1740:'Konfigurera med assistenten',
1741:'Beskriv hur ert team arbetar. Assistenten tar fram ett förslag på projekt, statusar, etiketter, fält och vyer som en uppsättning ändringar. Inget ändras förrän du granskar och tillämpar förslaget.',
1743:'Konversation med inställningsassistenten',1745:'Inställningsassistent',
1747:'Assistenten nådde gränsen för antalet steg i det här meddelandet. Skicka ett nytt meddelande för att fortsätta.',
1748:'Inställningsassistenten arbetar',1749:'Inställningsassistenten arbetar. Det kan ta upp till två minuter.',
1751:'Osäker på var du ska börja? Välj ett exempel och redigera det.',
1752:'Vi är ett supportteam med fem personer. Ärenden kommer in via e-post och behöver ett första svar inom en dag.',
1753:'Vi bygger en mobilapp med tvåveckorssprintar, en designgranskning och ett kvalitetskontrollsteg före lansering.',
1754:'Vi är en byrå med ett projekt per kund. Följ upp kunden, budgeten och tidsfristen.',
1756:'Enter skickar meddelandet. Shift+Enter börjar på en ny rad.',
1761:'Skickas till {model} på {host}: dina meddelanden, arbetsytans konfiguration och medlemmarnas namn. Poster och kommentarer skickas aldrig.',
1770:'Den här konversationen är full. Fortsätt i en ny konversation så tar assistenten med sig förslaget.',
1772:'Meddelandet har inte besvarats',1774:'Konfigurera en chattmodell',
1776:'Leverantören av modellen svarade inte ({detail}). Ditt meddelande blev obesvarat.',
1778:'Inställningsassistenten är avstängd.',
1782:'Det hittillsvarande förslaget sparas.',
1785:'Konfigurationsändringar som personer och agenter har tagit fram. Inget ändras förrän en ägare eller administratör tillämpar dem.',
2142:'Ta fram förslag på projekt, statusar, etiketter, fält och vyer från en arbetsmall. Inget ändras förrän en ägare eller administratör granskar och tillämpar förslaget.',
2263:'Börjar {date}'
}
delta=polib.POFile();delta.metadata=p.metadata.copy();log=[]
for i,t in changes.items():
 e=p[i];assert e.msgctxt==str(i)
 assert structure(e.msgid)==structure(t),(i,e.msgid,t)
 log.append({'key':src[i].msgctxt,'source':e.msgid,'before':e.msgstr,'after':t})
 e.msgstr=t;e.flags=[f for f in e.flags if f!='fuzzy']
 delta.append(polib.POEntry(msgctxt=e.msgctxt,msgid=e.msgid,msgstr=t))
 js[src[i].msgctxt]=t
p.save('meadow-context-419.po');delta.save('meadow-delta-419.po')
json.dump(js,open('meadow-sv-context-419.json','w'),ensure_ascii=False,indent=2)
json.dump(log,open('meadow-context-419-log.json','w'),ensure_ascii=False,indent=2)
print('Korrigerade',len(log))
