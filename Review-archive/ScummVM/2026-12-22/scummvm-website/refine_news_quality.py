import json
from pathlib import Path
import polib
b=Path(__file__).parent
p=polib.pofile(str(b/'news-sv-reviewed-candidate.po'))
fixes={
'20020308.content': [('Sam and Max är nu slutförbart!', 'Sam and Max går nu att spela färdigt!'),('Många buggar har åtgärdats.', 'Många fel har rättats.')],
'20021207.content': [('efter den efterföljande slashdotting och fan backlash från er, våra användare, att förhandla om ett avtal', 'efter den efterföljande uppmärksamheten på Slashdot och era protester, ni användare, att förhandla fram en överenskommelse'),('buggfixar', 'felrättningar'),('gui i spelet', 'gränssnitt i spelet'),('inbyggd launcher', 'inbyggd spelstartare'),('nya utgåvar oftare', 'nya utgåvor oftare'),('Open Source', 'öppen källkod'),('hämta ner den jäkla saken', 'hämta den där saken'),('Release Notes', 'versionsnyheter')],
'20040401.content': [('Sierras spelserierna SCI och AGI', 'Sierras spelserier SCI och AGI'),('Frotz Z-machine interpreter', 'Frotz, en Z-maskintolk'),('Revolution software', 'Revolution Software'),('Palm/PocketPC PDA:er', 'Palm- och PocketPC-handdatorer'),('de retrospektiva motorerna', 'de äldre spelmotorerna')],
'20050830.content': [('Basically, vi behöver dig', 'I korthet behöver vi din hjälp'),('i vår wiki', 'på vår wiki'),('en intressant spara mitt i ett spel', 'en intressant sparfil mitt i ett spel'),('en enda stillbildsbild', 'en enda stillbild')],
'20060527.content': [('dödade zillioner buggar', 'rättade mängder av fel'),('några Humongous Entertainment-spel där kompatibiliteten har förbättrats avsevärt', 'kompatibiliteten med några Humongous Entertainment-spel har förbättrats avsevärt'),('2 helt nya spel', 'två helt nya spel')],
'20061029.content': [('bugfix-versionen', 'felrättningsutgåvan'),('Det var många viktiga bugfixar', 'Den innehåller många viktiga felrättningar'),('binära filer', 'binärfiler'),('hämta ner', 'hämta')],
'20070520.content': [('aktuella SVN-byggnader', 'aktuella SVN-versioner'),('ScummVM bug tracker.', 'ScummVM:s felrapporteringssystem.'),('är du bunden att hamna i fängelse', 'lär du hamna i fängelse'),('blev parollad', 'blev villkorligt frigiven')],
'20110712.title': [('Alla dina pitchar', 'Alla dina basgångar'),(' Släppt!', ' släppt!')],
'20160525.content': [('bugdin upplevelse tracker', 'felrapporteringssystemet'),('Android-porten kommer nu i två smaker', 'Android-porten finns nu i två varianter'),('känn er fria att gå vidare och', 'hämta gärna'),('OpenGL-baserade, och', 'OpenGL-baserade och'),('hämta ner', 'hämta')],
'20220605.content': [('favorithemisfär', 'favorithemisfär'),('utgåva testing list', 'testlista för utgåvan'),('stabila byggen', 'stabila versioner'),('utvecklingsbyggen', 'utvecklingsversioner')],
'20171122.content': [('utgåvar hittills', 'utgåvor hittills')],
'20171217.content': [('communitymedlemmar', 'gemenskapsmedlemmar')],
'20230303.content': [('ScummVM Android port', 'ScummVM:s Android-port'),('Google Play Store', 'Google Play Butik'),('teamutvecklare', 'utvecklare i teamet'),('buggfixar', 'felrättningar')],
'20231206.content': [('affiliateprogram', 'partnerprogram'),('affiliatelänkar', 'partnerlänkar')],
'20230226.content': [('autoupdateraren', 'den automatiska uppdateraren')],
'20020308.title': [],
}
for ctx,repls in fixes.items():
 e=next((x for x in p if x.msgctxt==ctx),None)
 if e is None: continue
 t=e.msgstr
 for old,new in repls:
  if old in t: t=t.replace(old,new)
  elif new not in t: raise SystemExit(f'Phrase not found in {ctx}: {old}')
 e.msgstr=t

# Restore source markup and translate the deliberately fragmented quote without losing emphasis.
e=next(x for x in p if x.msgctxt=='20040309.content')
old='''> Hur som helst, för att svara på din fråga, för att komma in i spelindustrin, **bryter du dig in på Sony-festen på E3, går runt och säger ”Online multi**p**layer i**s** the future”, och om ingen**y** har anställt dig vid 23:00, sov med den första personen du hör prata antingen japanska eller franska. Fungerade för mig!

\- Tim S**ch**afer, som man kan se **på**[DoubleFine](http://www.doublefine.com/news.htm), svarar på **ett** n**ut**ty fan**s** e-post.'''
new='''> För att svara på frågan: om du vill in i spelbranschen, **bryt** dig in på Sonys fest under E3, gå **runt** och **säg** att ”onlinespel med **flera** spelare **är** framtiden”, och om **ingen** har anställt dig senast klockan 23, sov med den första personen du hör tala japanska eller franska. Det fungerade för mig!

\- Tim S**ch**afer, som man kan se **på** [DoubleFine](http://www.doublefine.com/news.htm), svarar på **ett** **knasigt** mejl från **ett fan**.'''
previous='''> För att svara på frågan: om du vill in i spelbranschen, **b**ryt dig in på Sonys fest under E3, gå r**u**nt och säg att ”flers**p**elarläget ä**r** framtiden”, och om ingen har anställt dig senast klockan 23, sov med den första personen du hör tala japanska eller franska. Det fungerade för mig!\n\n\\- Tim S**ch**afer, som man kan se **på** [DoubleFine](http://www.doublefine.com/news.htm), svarar på **ett** n**ött**igt e-postmeddelande från en fan**s**.'''
if new in e.msgstr: pass
else:
 start=e.msgstr.find('> För att svara på frågan')
 if start<0: start=e.msgstr.find('> Hur som helst, för att svara på din fråga')
 end=e.msgstr.find('Slutligen vill Ender',start)
 if start<0 or end<0: raise SystemExit('Could not isolate 20040309 quoted paragraphs')
 e.msgstr=e.msgstr[:start]+new+'\n\n'+e.msgstr[end:]
# Preserve the exact italic emphasis in newer articles while keeping Swedish wording.
e=next(x for x in p if x.msgctxt=='20260302.content')
e.msgstr=e.msgstr.replace('Detta äventyr från Cryo Interactive från 2001', 'Detta äventyr från _Cryo Interactive_ från 2001')
e=next(x for x in p if x.msgctxt=='20171217.content')
for g in ['Cranston Manor','Full Pipe','Gabriel Knight','Gabriel Knight 2',"King's Quest VII","King's Questions",'Leisure Suit Larry 6 (hi-res)','Leisure Suit Larry 7','Lighthouse','Mixed-Up Mother Goose Deluxe','Phantasmagoria','Phantasmagoria 2',"Plumbers Don't Wear Ties",'Police Quest 4','RAMA','Riven: The Sequel to Myst','Shivers','Space Quest 6','Starship Titanic','The Dark Crystal','Time Zone',"Torin's Passage",'Ulysses and the Golden Fleece']:
 e.msgstr=e.msgstr.replace('* _'+g+'_', '* *'+g+'*')
e=next(x for x in p if x.msgctxt=='20261015.content')
e.msgstr=e.msgstr.replace('_The Colony_','The Colony')
e.msgstr=e.msgstr.replace('The Colony var ett ovanligt ambitiöst spel', '_The Colony_ var ett ovanligt ambitiöst spel')
e.msgstr=e.msgstr.replace('*Macworld*','Macworld').replace('*Virtus WalkThrough*','Virtus WalkThrough')

# Additional confirmed defects from the full Swedish text scan.
for e in p:
 t=e.msgstr
 t=t.replace('utgåvar','utgåvor')
 t=t.replace('buggfixar','felrättningar').replace('bugfixar','felrättningar')
 t=t.replace('autoupdateraren','den automatiska uppdateraren')
 t=t.replace('communitymedlemmar','gemenskapsmedlemmar')
 t=t.replace('i vårt community','i vår gemenskap').replace('vårt community','vår gemenskap').replace('communityn','gemenskapen')
 t=t.replace('hämta ner','hämta').replace('ladda ner','hämta')
 t=t.replace('dagliga byggen','dagliga utvecklingsversioner').replace('daglig build','daglig utvecklingsversion').replace('daily build','daglig utvecklingsversion')
 t=t.replace('dagliga builds','dagliga utvecklingsversioner').replace('SVN-snapshot','SVN-utvecklingsversion')
 t=t.replace('ScummVM bug tracker','ScummVM:s felrapporteringssystem').replace('Bug tracker','felrapporteringssystem').replace('bug tracker','felrapporteringssystem')
 t=t.replace('vår tracker','vårt felrapporteringssystem').replace('vår patch tracker','vår patchspårare')
 t=t.replace('gamepad-emulering','emulering av handkontroll').replace('gamepad','handkontroll')
 t=t.replace('autoupdateraren','den automatiska uppdateraren').replace('autouppdateraren','den automatiska uppdateraren')
 t=t.replace('daglig build','daglig utvecklingsversion').replace('daily build','daglig utvecklingsversion')
 t=t.replace('nynedladdad','nyhämtad').replace('bugginlämning','felrapportering')
 t=t.replace('[Downloads]','[Hämtningar]').replace('[downloads page]','[hämtningssida]')
 t=t.replace('support data file','stödfil')
 t=t.replace('online multiplayer','onlinespel').replace('Online multiplayer','Onlinespel')

 t=t.replace('scalers','bildskalare')
 if e.msgctxt=='20170617.content':
  t=t.replace("För *Ulysses and the Golden Fleece* vi för närvarandestöder budgetversionen Load 'N' Go.", "För *Ulysses and the Golden Fleece* har vi för närvarande stöd för budgetversionen Load 'N' Go.")
 if e.msgctxt=='20061029.content':
  t=t.replace('felrättningsversionen 0.9.1 ScummVM', 'felrättningsutgåvan av ScummVM 0.9.1')
 if e.msgctxt=='20060425.content':
  t=t.replace('och posta alla buggar ni hittar till vår [felrapporteringssystem]', 'och rapportera alla fel ni hittar i vårt [felrapporteringssystem]')
 if e.msgctxt=='20230303.content':
  t=t.replace('community av speltestare', 'gemenskap av speltestare').replace('community av', 'gemenskap av')
  t=t.replace('felrapportering', 'felrapportering')
 if e.msgctxt=='20230423.content':
  t='Efter några månaders betatestning, värdefull återkoppling från testarna och intensivt felrättningsarbete är ScummVM:s Android-port tillbaka i Google Play Butik med en ny stabil version! Den innehåller alla [senaste funktionerna i ScummVM 2.7.0](https://downloads.scummvm.org/frs/scummvm/2.7.0/ReleaseNotes.html) och Android-specifika förbättringar.\n\n'+t.split('\n\n',1)[1]
  t=t.replace('community av speltestare', 'gemenskap av speltestare').replace('buggpressning', 'intensivt felrättningsarbete')
 if e.msgctxt=='20170617.content':
  t=t.replace("För *Ulysses and the Golden Fleece* har vi för närvarande stöd för budgetversionen Load 'N' Go.", "För *Ulysses and the Golden Fleece* stöder vi för närvarande budgetversionen Load 'N' Go.")
 e.msgstr=t

# Small exact spell/grammar corrections surfaced by the Hunspell and full-text scan.
for e in p:
 t=e.msgstr
 t=t.replace('utgåvar hittills','utgåvor hittills')
 if t!=e.msgstr:e.msgstr=t
# Save revised complete Swedish candidate and synchronize live-unit JSON.
p.save(str(b/'news-sv-reviewed-candidate.po'))
rows=json.loads((b/'news-sv-reviewed-candidate-units.json').read_text())
by={e.msgctxt:e for e in p}
for r in rows:r['target']=[by[r['context']].msgstr]
(b/'news-sv-reviewed-candidate-units.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
print('applied scoped full-file QA corrections')
