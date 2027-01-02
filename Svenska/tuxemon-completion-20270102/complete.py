from pathlib import Path
import polib,json,hashlib
o=Path(__file__).parent
p=polib.pofile(str(o.parent/'tuxemon-dialogue-fidelity-20270102/base.sv.po'))
missing=p.untranslated_entries()
texts="""En teknikhandbok som lär ut Allt in.
Oxstav
Ett inspirerande vapen för en uråldrig Tuxemon.
Ett blixtsnabbt hugg.
Klinga
Användaren lägger ut en bomb.
Bomb
En metallbit slungas snabbt mot målet.
Kula
Användaren dyker under vattnet och exploderar sedan uppåt och skadar målet.
{user} dyker under vattnet!
{user} lyckas inte dyka!
Sjunkbomb
Användaren sprutar en stråle av intensiv eld mot motståndaren.
Eldkastare
En välriktad harpun som kan fälla till och med en vit val.
Harpun
Användaren skjuter en salva vassa isbitar mot motståndaren.
Istappsspjut
Användaren sticker snabbt målet med en nål eller taggar.
Nål
En frätande projektil som exploderar vid träff, orsakar skada och förgiftar motståndaren.
Rostbomb
Användaren slår till med en snabb och kraftfull svärdsliknande attack.
Sabel
Användaren slungar iväg en salva vassa splitter som orsakar omfattande skada.
Splitter
Användaren kastar en dödlig salva kaststjärnor och stärker sin egen beslutsamhet för varje träff.
Shuriken
En våldsam explosion av sömnpulver hotar att få båda kämparna att somna till.
Sömnbomb
Användaren svingar en vass klinga och utdelar en kraftfull skärande attack.
Hugg
Användaren utdelar ett kraftigt slag med sin stav.
Stavslag
Användaren klämmer åt om motståndarens hals och stänger av lufttillförseln.
Strypning
Användaren utdelar ett snabbt, precist slag mot en känslig punkt.
Spets
Tungan sticks in i motståndaren och suger ut dess blod.
Tungspjut
Användaren skjuter en salva vassa träpilar med otrolig snabbhet och precision.
Huggorm
Kristall
Den strider med sin bambustav, som den också använder för att hålla balansen.
Svärdet är egentligen en antenn som den har odlat fram och brutit av för ändamålet.
Den skjuter vassa, giftiga taggar från klorna för att skrämma bort dem som hotar dess undervattenskolonier.
Den använder klorna för att skära ut sitt skjutvapen ur trä och använder det till kraftfulla attacker på avstånd.
MAUAI överlämnar sig åt andarna från förlorade krigare som är fångade i dess vapen.
NINJASMINE förgiftar snabbt sina motståndare med sina två giftsvärd.
PUPARMOR har en så hård kokong att människor knockas om en sådan släpps på dem. Förr laddades de i kanoner och katapulter.
Den kan frammana en hillebard när den behöver en.
Skytt
Revolverskytt
Snabbdrag
Att känna hur de vrider sig och skakar när du fysiskt tvingar dem till underkastelse …|… det är en underbar upplevelse. Att för en gångs skull veta att du styr vapnet och inte tvärtom.
Jag arbetar på en jättelik kanon!
Den kan behöva lite mer arbete.
Vii … surr … mål låst
Oj då. Titta på det där. De där demonstranterna kommer inte att förstå vad som träffade dem.
Är ni här för investerarpresentationen? |Nimrod-aktier är ett bra köp – arméer behöver alltid vapen!
Jag ska kalla mitt band ”Machine Gun Fellows”.
Ordningshållningen skulle bli mycket enklare med lite militär utrustning, min vän. … Vem är du?
Frågan om militär utrustning var hypotetisk, okej?
Mina vapen har vunnit krig och slagit ner uppror i varje hörn av världen, och du tror att du har en chans mot mig?
Vakt, hämta prototyperna i testrummet. Vi kanske åtminstone kan rädda något!
E-post från Bowie till Tru| ’Jag behöver din hjälp att hitta den försvunna prototypen. Den sågs senast i testrummet.’
Anteckning| ’Jag har fått en förfrågan från militären om vår utrustning. Låt oss diskutera hur vi ska gå vidare.’
Anteckning| ’Vi måste rädda det som finns kvar av prototypen och bygga upp den igen. Vi kan träffas i testrummet och diskutera saken.’
Jodå, det är jag som har uppfunnit de extrema bojorna.|Vad är det, frågar ni?|Bara ett par så starka bojor att inte ens en drake kan komma loss ur dem.|De används i förvaringsenheten för att se till att inga infekterade Tuxemon rymmer.
Nash: De extrema bojorna är vårt säkraste förvaringssystem hittills.|Med de här bojorna kan inte ens den starkaste Tuxemon bryta sig ut ur förvaringsenheten.
Reese: Bra. Vi har inte råd med fler rymningar, inte när sjukdomsutbrottet håller på att gå över styr.|De här bojorna får vara så effektiva som du säger.
Nash: Jag garanterar det. Materialet och konstruktionen går inte att forcera.|Så länge vi håller våra Tuxemon ordentligt fastlåsta i de här bojorna kommer sjukdomen ingenstans.
Din väldiga yxa klyver stocken mitt itu.
Aha, det är för sent för dig!|Direkt ur födelsegropen … de perfekta monstren!|Drokoros gener har inkuberats i drakägg som Shaft grävde upp … och förenats med tre dödliga robotar som Nimrod konstruerat.|Samarbetets kraft … och jag håller den i mina händer.
Drokoro tillhör oss!|Vi fick Shaft att gräva upp den under väg 3, och vi hade fått behålla den om inte den där förargliga ungen hade stört våra planer.|Nu är det dags för Pelarna att förena sina krafter och ta fullständig makt över regionen!|Alltför länge har vi låtit katedralen och allmänheten bestämma vad man får och inte får göra med Tuxemon.|När vi använder Greenwashs fusionsteknik för att förena denna Drokoro med de dödliga robotar som Nimrod byggt blir vi ostoppbara!|Och det bästa är att Omnichannel kommer att säga till allmänheten att allt detta ligger i deras eget intresse – och allmänheten kommer att tro dem!
Med skalpellen kan man rädda ett liv eller göra slut på det.
Pid: 0, comm: swapper Tainted: T   U|       ----------------| 6.9.20-0420.el6.x86_64 #1| Call Trace:
Sponsrat av Nimrod. ”Om inte vi sålde dem skulle någon annan göra det!”
Tuxemon är kraftfulla vapen som har stridit vid människors sida så länge det har funnits krig.|Grottmålningar visar hur förhistoriska människor tränade sabeltandade Rockat för att slåss mot vilda Wolffsky.
En forntida kejsarmakts symbol var Eaglace, eftersom dess härförare och spanare red på Eaglace när riket invaderade från det iskalla norr.|I dag tränar sjukvårdsteamen i vår mäktiga republik med Agnidon som skydd och transportmedel.
Men snart kan både Tuxemon och människor bli överflödiga. Våra företagssponsorer på Nimrod utvecklar robotteknik som kan göra krig till en blodlös angelägenhet.|Så länge kan du gå med i Nimrods ordningsstyrka och få bra lön, gratis utbildning och ett äventyrligt liv.
Här är en teknikhandbok som du kan ha nytta av: Klinga.|Tekniken går före de flesta andra och låter även en långsam varelse få övertaget.|Jag läker också dina Tuxemon.""".splitlines()
assert len(texts)==len(missing),(len(texts),len(missing))
changes=[]
for e,t in zip(missing,texts):
 t=t.replace('|',chr(10))
 source=e.comment.removeprefix('English: ')
 lines=source.split(chr(10))
 if t.count(chr(10))!=len(lines)-1:
  words=' '.join(t.split()).split()
  total=sum(len(w)+1 for w in words)
  source_total=sum(len(x.strip())+1 for x in lines)
  result=[];used=0;weight=0
  for line in lines[:-1]:
   weight+=len(line.strip())+1
   target=total*weight/source_total
   pos=0;best=None
   for j,w in enumerate(words):
    pos+=len(w)+1
    if j>=len(words)-1:break
    score=abs(used+pos-target)
    if best is None or score<best[0]:best=(score,j+1,pos)
   if best is None:break
   _,cut,pos=best
   result.append(' '.join(words[:cut]));words=words[cut:];used+=pos
  result.append(' '.join(words))
  t=chr(10).join(result)
 changes.append(dict(id=e.msgid,source=e.comment.removeprefix('English: '),target=t))
 e.msgstr=t
p.save(str(o/'sv.po'))
f=polib.POFile();f.metadata=p.metadata.copy()
for e in p:
 if e.msgid in {c['id'] for c in changes}:f.append(polib.POEntry(msgid=e.msgid,msgstr=e.msgstr))
f.save(str(o/'focused.po'))
(o/'changes.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2)+'\n')
(o/'text.txt').write_text('\n'.join(c['target'] for c in changes)+'\n')
print('Translated',len(changes),'remaining',len(p.untranslated_entries()))
