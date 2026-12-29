import json,polib,yaml,xml.etree.ElementTree as ET,re,collections,pathlib
P=pathlib.Path
def units(c):return json.load(open('blocked-units-422/'+c.replace('/','--')+'.json'))['rows']
def po():return polib.POFile()
out=P('blocked-qa-424');out.mkdir(exist_ok=True)
stats={}
def save(c,entries,expected,skipped=0):
 p=po();p.metadata={'Language':'sv','Content-Type':'text/plain; charset=UTF-8','Plural-Forms':'nplurals=2; plural=(n != 1);'}
 for k,s,t in entries:
  if isinstance(s,list):
   if len(s)>1 and s[1]:
    a=s[0] or s[1];b=s[1]
    assert isinstance(t,list) and len(t)==2,(c,k,t)
    p.append(polib.POEntry(msgctxt=k,msgid=a,msgid_plural=b,msgstr_plural={0:t[0],1:t[1]}))
   elif s[0]:p.append(polib.POEntry(msgctxt=k,msgid=s[0],msgstr=t[0] if isinstance(t,list) else t))
  elif s:p.append(polib.POEntry(msgctxt=k,msgid=s,msgstr=t))
 p.save(str(out/(c.replace('/','--')+'.po')))
 stats[c]={'expected':expected,'qa_entries':len(p),'empty_source_skipped':skipped,'empty_targets':sum(not e.msgstr and not any(e.msgstr_plural.values()) for e in p)}
# Context and source are verified against the live API snapshot.
for c,f in [('abstract-play/gameslib-results','abstract-results-complete-local.po'),('darktable/darktable-ui','darktable-context-418.po'),('libreget/frontend','libreget-weblate-live-421.po'),('openhangar/openhangar','openhangar-weblate-427.po')]:
 p=polib.pofile(f);u=units(c);entries=[]
 lookup=collections.defaultdict(list)
 for r in u:lookup[(r['context'] or '',r['source'][0])].append(r)
 for i,e in enumerate(p):
  key=(e.msgctxt or '',e.msgid)
  assert len(lookup[key])==1,(c,key)
  r=lookup[key][0]
  t=[e.msgstr_plural.get(j,'') for j in range(2)] if e.msgid_plural else e.msgstr
  entries.append((str(r['id']),r['source'],t))
 save(c,entries,len(u))
c='helixscreen/helixscreen';u=units(c);d=yaml.safe_load(P('helixscreen-sv-context-426.yml').read_text())['translations']
entries=[(str(r['id']),r['source'],d[r['source'][0]]) for r in u if r['context']!='locale']
save(c,entries,len(u),1)
c='meadowboard/web';u=units(c);m=json.load(open('blocked-draft-input/'+c+'/manifest.json'));p=polib.pofile('meadow-context-419.po')
lookup={r['context']:r for r in u};entries=[]
for e in p:
 k=m[int(e.msgctxt)]['path'][0];r=lookup[k];assert r['source'][0]==e.msgid
 entries.append((str(r['id']),r['source'],e.msgstr))
save(c,entries,len(u))
c='pokemon-studio/pokemon-studio';u=units(c);d=json.load(open('pokemon-sv-weblate-422.json'))
save(c,[(str(r['id']),r['source'],d[r['context']]) for r in u],len(u))
c='rotorflight/rotorflight-configurator';u=units(c);d=json.load(open('rotorflight-sv-current-draft.json'))
entries=[(str(r['id']),r['source'],d[r['context']]['message']) for r in u if r['source'][0]]
save(c,entries,len(u),sum(not r['source'][0] for r in u))
c='yumaplayer/yumaplayer';u=units(c);root=ET.parse('yumaplayer-sv-weblate-427.xml').getroot()
d={e.attrib['name']:e for e in root}
def unandroid(s):
 return re.sub(r'\\([\\\x27\x22nrt])',lambda m:{'n':'\n','r':'\r','t':'\t'}.get(m[1],m[1]),s or '')
entries=[]
for r in u:
 e=d[r['context']]
 if e.tag=='plurals':
  v={x.attrib['quantity']:unandroid(x.text) for x in e}
  t=[v.get('one',v['other']),v['other']]
 else:t=unandroid(e.text)
 entries.append((str(r['id']),r['source'],t))
save(c,entries,len(u))
json.dump(stats,open(out/'manifest.json','w'),ensure_ascii=False,indent=2)
print(json.dumps(stats,ensure_ascii=False))
