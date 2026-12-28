import polib, pathlib, json, gettext, glob,collections
from babel import Locale
D=pathlib.Path(__file__).parent
en=Locale.parse('en');sv=Locale.parse('sv')
lookup={v.casefold():sv.languages[k] for k,v in en.languages.items() if k in sv.languages}
for domain in ['iso_639-2','iso_639-3','iso_639-5','iso_639']:
 try:
  tr=gettext.translation(domain,localedir='/usr/share/locale',languages=['sv'])
  for a,b in tr._catalog.items():
   if isinstance(a,str) and isinstance(b,str) and a and b!=a:lookup.setdefault(a.casefold(),b)
 except FileNotFoundError:pass
special={'Frisian':'frisiska','Yi':'yi','Maori':'maoriska','Ndebele':'ndebele','Oriya':'oriya','Sinhalese':'singalesiska','Sotho':'sotho','Tonga':'tonga','Bengali':'bengaliska','Khmer':'khmer','Simplified Chinese':'förenklad kinesiska','Traditional Chinese':'traditionell kinesiska','Simplified Chinese (Mainland)':'förenklad kinesiska (Fastlandskina)','Traditional Chinese (Taiwan)':'traditionell kinesiska (Taiwan)','Traditional Chinese (Hongkong)':'traditionell kinesiska (Hongkong)','Portuguese (Brazil)':'portugisiska (Brasilien)','Simplified Chinese (Singapore)':'förenklad kinesiska (Singapore)','Simplified Chinese (Malaysia)':'förenklad kinesiska (Malaysia)','Traditional Chinese (Macau)':'traditionell kinesiska (Macao)','Mandarin Chinese':'mandarinkinesiska','Yue Chinese':'kantonesiska','Min Nan Chinese':'min nan-kinesiska','Wu Chinese':'wu-kinesiska','Hakka Chinese':'hakka','Unknown':'okänt','Haitian; Haitian Creole':'haitisk kreol','Norwegian Nynorsk':'nynorska','Norwegian Bokmål':'norskt bokmål','Ossetian; Ossetic':'ossetiska','Chichewa; Nyanja':'chewa','Pushto':'pashto','Marshall':'marshallesiska','Slavic':'slaviska språk','Gaelic':'skotsk gaeliska','Raeto-Romance':'rätoromanska','Letzeburgesch':'luxemburgiska'}
sports=dict(zip('Activity|Running|Cycling|Fitness equipment|Swimming|Training|Walking|Cross-country skiing|Alpine skiing|Snowboarding|Rowing|Mountaineering|Hiking|Multisport|Paddling|E-biking|Golf|Rock climbing|Snowshoeing|Stand-up paddleboarding|Kayaking|HIIT|Sport {number}|Treadmill running|Trail running|Track running|Indoor cycling|Road cycling|Mountain biking|Gravel cycling|Pool swimming|Open water swimming|Indoor rowing|Strength training|Cardio training'.split('|'),'Aktivitet|Löpning|Cykling|Träningsutrustning|Simning|Träning|Promenad|Längdskidåkning|Alpin skidåkning|Snowboard|Rodd|Bergsbestigning|Vandring|Multisport|Paddling|Elcykling|Golf|Klippklättring|Snöskovandring|Paddling på ståbräda|Kajakpaddling|HIIT|Sport {number}|Löpning på löpband|Terränglöpning|Banlöpning|Inomhuscykling|Landsvägscykling|Mountainbike|Gravelcykling|Bassängsimning|Simning i öppet vatten|Inomhusrodd|Styrketräning|Konditionsträning'.split('|')))
for key in ['neodb/neodb','openexpress/openexpress']:
 src=polib.pofile(str(D/'live-sources'/key/'source.po'));out=polib.POFile()
 out.metadata={'Language':'sv','Content-Type':'text/plain; charset=UTF-8','Plural-Forms':'nplurals=2; plural=(n != 1);'}
 missing=[]
 for e in src:
  if key.startswith('neodb'):
   if not any('common/models/lang.py' in f for f,n in e.occurrences):continue
   t=special.get(e.msgid,lookup.get(e.msgid.casefold()))
   if t and e.msgid not in special:t=t.lower()
  else:
   if e.msgctxt!='sport':continue
   t=sports.get(e.msgid)
  if not t:missing.append(e.msgid);continue
  out.append(polib.POEntry(msgid=e.msgid,msgctxt=e.msgctxt,msgstr=t))
 p=D/'language-sports-reviewed'/key;p.mkdir(parents=True,exist_ok=True)
 out.save(str(p/'sv.po'))
 print(key,len(out),'missing',missing)
