import re, json, pathlib, collections, polib
root=pathlib.Path(__file__).resolve().parent
workspace=root.parent
s=(root/'live-source-en.po').read_text()
s=re.sub(r'^#(?=[A-Za-z])','# ',s,flags=re.M)
s=re.sub(r'^((?:msgid|msgstr(?:\[\d+\])?|msgctxt)\s+"(?:[^"\\]|\\.)*")\s+#.*$',r'\1',s,flags=re.M)
w=polib.pofile(s)
original_english={e.msgid:e.msgstr for e in w}
w[:]=[e for e in w if e.msgid]
en=polib.pofile(str(workspace/'tuxemon-sv-current/base.en.po'))
sv=polib.pofile(str(workspace/'tuxemon-full-sv-20261231/delivery/mods/tuxemon/l18n/sv_SE/LC_MESSAGES/base.po'))
sd={e.msgid:e.msgstr for e in sv}
ed=collections.defaultdict(set)
rev=collections.defaultdict(set)
def norm(s):
 s=s.replace('honour','honor').replace('rumoured','rumored').replace('utilises','utilizes').replace('armour','armor').replace('colours','colors').replace('realise','realize').replace('moulds','molds').replace('Centre','Center').replace('centre','center').replace('travellers','travelers').replace('traveller','traveler').replace('grey','gray')
 return ' '.join(s.split())
for e in en:
 if e.msgid and e.msgstr:
  ed[e.msgid].add(norm(e.msgstr))
  if sd.get(e.msgid): rev[norm(e.msgstr)].add(sd[e.msgid])
manual_path=root/'manual.json'
manual=json.loads(manual_path.read_text()) if manual_path.exists() else {}
missing=[]
for e in w:
 if not e.msgid: continue
 english=e.msgstr
 if e.msgid in manual: e.msgstr=manual[e.msgid]
 elif norm(english) in ed[e.msgid] and sd.get(e.msgid): e.msgstr=sd[e.msgid]
 elif english and len(rev[norm(english)])==1: e.msgstr=next(iter(rev[norm(english)]))
 else: missing.append([e.msgid,english]);e.msgstr=''
for e in w:
 if not e.msgstr: continue
 if e.msgid=='spyder_cottontown_hackerintro':
  e.msgstr='Hallå, vilken häftig Tuxemon! Får jag se kvittot? \n ... \n Jag skojar bara, jag anade att du inte hade skaffat den genom, tja, officiella kanaler. \n I åratal har de fem pelarna kontrollerat de starkaste Tuxemon. Skulle det inte vara kul att ge dem ett litet stick i ögat? \n ... \n Bra! Jag har ett projekt åt dig. Träffa mig på kaféet!'
 if e.msgid=='spyder_wayfarer_maniac':
  e.msgstr='Mina Tuxemon är inte sjuka! Det här är bara en ursäkt för att sälja medicin vi inte behöver. \nNär jag var i din ålder hade vi ingen medicin. Vi badade i fjällbäckar, och blev man snuvig så fick man tåla det! \nFörresten såg jag ordningsvakterna komma längs väg 4 innan någon ens hade snörvlat, så hur kunde … \n ... \n Ah ah atjo! \n ... \nDet betyder ingenting. Det kliar bara i näsan.'
 if e.msgid in {'spyder_greenwash_looten1','spyder_greenwash_looten2'}: e.msgstr=e.msgstr.replace('\n',' ')
 if e.msgid=='moreannouncement2': e.msgstr=e.msgstr.replace('Jag inser att det här är en chock', '\nJag inser att det här är en chock')
 if (e.msgid.endswith('\n') or original_english.get(e.msgid,'').endswith('\n')) and not e.msgstr.endswith('\n'): e.msgstr+='\n'
w.metadata.update({'Project-Id-Version':'Tuxemon','MIME-Version':'1.0','Content-Transfer-Encoding':'8bit','Language':'sv','Content-Type':'text/plain; charset=UTF-8','Plural-Forms':'nplurals=2; plural=(n != 1);'})
w.save(str(root/'sv.po'))
(root/'remaining.json').write_text(json.dumps(missing,ensure_ascii=False,indent=2)+'\n')
print('translated',sum(bool(e.msgstr) for e in w),'remaining',len(missing))
