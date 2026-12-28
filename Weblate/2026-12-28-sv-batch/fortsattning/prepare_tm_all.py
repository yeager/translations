import pathlib,json,polib,re,collections
D=pathlib.Path(__file__).parent
tm=json.loads((D/'tm-all-consensus.json').read_text())
active=json.loads((D/'verified-live.json').read_text())
overrides={'No data available':'Inga data tillgängliga','Show this help':'Visa den här hjälptexten','Show keyboard shortcuts':'Visa kortkommandon','Check for Update':'Sök efter uppdateringar','Add new account':'Lägg till ett nytt konto','Zoom to Selection':'Zooma till markeringen','Failed to delete':'Det gick inte att ta bort','Save to File':'Spara till fil'}
exclude={'Left to right','Right to left','is greater than','is less than','is greater than or equal to','is less than or equal to','is equal to','is not equal to','does not contain','expected one argument'}
tm={a:overrides.get(a,v['sv']) for a,v in tm.items() if a not in exclude and not re.search(r'[{}%<>]',a)}
out={}
for f in sorted((D/'live-sources').glob('*/*/source.po')):
 key=str(f.parent.relative_to(D/'live-sources'))
 if active.get(key,{}).get('http')!=200:continue
 src=polib.pofile(str(f));p=polib.POFile()
 p.metadata={'Language':'sv','Content-Type':'text/plain; charset=UTF-8','Plural-Forms':'nplurals=2; plural=(n != 1);'}
 for e in src:
  if e.msgid not in tm or e.msgid_plural or e.obsolete:continue
  if any(t in (e.msgctxt or '').lower() for t in ('format','protocol','locale','direction','strftime','placeholder','code','enum')):continue
  p.append(polib.POEntry(msgid=e.msgid,msgctxt=e.msgctxt,msgstr=tm[e.msgid]))
 if len(p):
  d=D/'manual-tm-reviewed'/key.rsplit('/',1)[0];d.mkdir(parents=True,exist_ok=True)
  p.save(str(d/(key.rsplit('/',1)[1]+'.po')));out[key]=len(p)
print(out,'total',sum(out.values()))
