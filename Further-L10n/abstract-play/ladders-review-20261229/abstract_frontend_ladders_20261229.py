import requests,json,pathlib,polib,re,collections,subprocess,time
from auth import token
s=requests.Session();s.headers['Authorization']='Token '+token()
base='https://hosted.weblate.org/api/translations/abstract-play/frontend/'
def raw(lang):
 r=s.get(base+lang+'/file/',timeout=90);r.raise_for_status();return r.json()
def flat(x,p=''):
 out={}
 for k,v in x.items():
  key=p+'.'+k if p else k
  if isinstance(v,dict):out.update(flat(v,key))
  else:out[key]=v
 return out
en=flat(raw('en'));before=flat(raw('sv'))
changes={
'Ladder.createHelp':'Skapa en rankad korrespondensstege för en serie med ett tvåspelarspel och en spelvariant. Det finns en stege per serie.',
'Ladder.intro':'Korrespondensstegarna är ordnade efter placering (nr 1 överst). Du kan utmana spelare upp till fem steg ovanför dig på topplistan. Varje utmaning startar genast ett rankat parti utan godkännande eller matchningskö. När en lägre placerad spelare vinner klättrar spelaren uppåt. Lyckade försvar ger en svit av försvarsvinster. Den som försvarar sin plats kan få upp till tre samtidiga partier mot spelare nedanför sig. En plats är reserverad för spelaren direkt nedanför. Tidsgränserna på 36/120 timmar är absoluta och alla partier i stegen är rankade. Du kan inte starta ett nytt rankat parti mot samma motståndare förrän tre dagar efter ert senaste rankade parti i stegen. När du har aktiverat semester på webbplatsen kan du inte skicka nya utmaningar i stegen. Inaktivitetsavdrag gäller inte för rankningsstegar.',
'Ladder.introFull':'Korrespondensstegarna är ordnade efter placering (nr 1 överst). Du kan utmana spelare upp till fem steg ovanför dig på topplistan. Varje utmaning startar genast ett rankat parti utan godkännande eller matchningskö. När en lägre placerad spelare vinner klättrar spelaren uppåt. Lyckade försvar ger en svit av försvarsvinster. Den som försvarar sin plats kan få upp till tre samtidiga partier mot spelare nedanför sig. En plats är reserverad för spelaren direkt nedanför. Tidsgränserna på 36/120 timmar är absoluta och alla partier i stegen är rankade. Du kan inte starta ett nytt rankat parti mot samma motståndare förrän tre dagar efter ert senaste rankade parti i stegen. När du har aktiverat semester på webbplatsen kan du inte skicka nya utmaningar i stegen. Inaktivitetsavdrag gäller inte för rankningsstegar.',
'Ladder.formingBanner':'Stegen håller fortfarande på att bildas. I förhandsvisningen av topplistan ordnas medlemmarna efter sin ursprungliga spelstyrka tills fyra spelare har gått med och placeringarna har tilldelats.',
'stats.ladders.intros.leapfrog':'När en lägre placerad spelare vinner kan flera spelare flyttas i stegen. **Vunna placeringar** är summan av alla förbättringar i placering när partier avgörs.',
'stats.ladders.intros.tenure':'**Medlemskapstid** är antalet dagar sedan spelaren gick med i stegen. **Tid på placeringen** är hur länge spelaren haft sin nuvarande placering, räknat från det senast avgjorda partiet eller från inträdesdatumet om placeringen är oförändrad.',
'stats.ladders.intros.activity':'Antal avgjorda rankade partier i stegen per medlem inom det valda urvalet.',
'Ladder.leftPreview':'Du lämnade stegen med {{points}} poäng.',
}
o=pathlib.Path('abstract-ladders-review-20261229');o.mkdir(exist_ok=True)
q=polib.POFile();q.metadata={'Language':'sv','Content-Type':'text/plain; charset=UTF-8'}
audit=[]
for k,t in changes.items():
 assert isinstance(en[k],str) and isinstance(before[k],str)
 assert collections.Counter(re.findall(r'{{[^{}]+}}',en[k]))==collections.Counter(re.findall(r'{{[^{}]+}}',t)),k
 q.append(polib.POEntry(msgctxt=k,msgid=en[k],msgstr=t))
 audit.append({'key':k,'source':en[k],'before':before[k],'after':t})
q.save(str(o/'delta.po'))
def subset(x,p=''):
 out={}
 for k,v in x.items():
  key=p+'.'+k if p else k
  if isinstance(v,dict):
   child=subset(v,key)
   if child:out[k]=child
  elif key in changes:out[k]=changes[key]
 return out
(o/'delta.json').write_text(json.dumps(subset(raw('en')),ensure_ascii=False,indent=2))
(o/'text.txt').write_text('\n'.join(changes.values()))
codes={}
for name,cmd in {'msgfmt':['msgfmt','--check-format','-o','/dev/null',str(o/'delta.po')],'lint':['l10n-lint','--format','json',str(o/'delta.po')],'hunspell':['hunspell','-d','sv_SE','-l'],'svlang':['svlang','--json','check','--file',str(o/'text.txt')],'svengelska':['svlang','--json','svengelska','--file',str(o/'text.txt')]}.items():
 r=subprocess.run(cmd,input=(o/'text.txt').read_text() if name=='hunspell' else None,text=True,capture_output=True,timeout=60)
 (o/(name+'.out')).write_text(r.stdout);(o/(name+'.err')).write_text(r.stderr);codes[name]=r.returncode
assert codes['msgfmt']==codes['lint']==0,codes
now=flat(raw('sv'))
assert all(now[x['key']]==x['before'] for x in audit)
with (o/'delta.json').open('rb') as f:
 r=s.post(base+'sv/file/',files={'file':('sv.json',f,'application/json')},data={'method':'translate','conflicts':'replace-translated'},timeout=120)
r.raise_for_status();time.sleep(3)
after=flat(raw('sv'));verified=all(after.get(k)==v for k,v in changes.items())
(o/'audit.json').write_text(json.dumps({'changes':audit,'checks':codes,'verified':verified,'response':r.json()},ensure_ascii=False,indent=2))
assert verified,r.json()
print('Verified',len(audit))
