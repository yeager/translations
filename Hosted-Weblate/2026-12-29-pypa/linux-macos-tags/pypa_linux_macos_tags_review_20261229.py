from pathlib import Path
import requests,json,subprocess,sys,time,polib
from auth import token
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry
out=Path(__file__).resolve().parent/'pypa-linux-macos-tags-review-20261229';out.mkdir(exist_ok=True)
s=requests.Session();s.headers['Authorization']='Token '+token()
s.mount('https://',HTTPAdapter(max_retries=Retry(total=8,backoff_factor=1,status_forcelist=[429,502,503,504],allowed_methods={'GET','PATCH'},respect_retry_after_header=True)))
def units(query=None):
 url='https://hosted.weblate.org/api/translations/pypa/packaging-python-org/sv/units/?page_size=100'
 if query:url+='&q='+query
 found={}
 while url:
  r=s.get(url,timeout=60);r.raise_for_status();j=r.json()
  found.update({u['id']:u for u in j['results']})
  url=j['next']
  if set(wanted)<=found.keys():break
 return found
translations={
214747238:"Det enkla schemat ovan räcker inte för offentlig distribution av wheel-filer till Linux-plattformar, eftersom det finns ett stort ekosystem av Linux-plattformar med små skillnader sinsemellan.",
214747239:"För dessa plattformar representerar standarden ``manylinux`` i stället en gemensam delmängd av Linux-plattformar. Den gör det möjligt att bygga wheel-filer med plattformstaggen ``manylinux`` som kan användas i de flesta vanliga Linux-distributioner.",
214747240:"Den nuvarande standarden är den framtidssäkra standarden :file:`manylinux_{x}_{y}`. Den definierar taggar på formen :file:`manylinux_{x}_{y}_{arch}`, där ``x`` och ``y`` är de huvud- och underversioner av glibc som stöds. Exempelvis bör ``manylinux_2_24_xxx`` fungera i alla distributioner som använder glibc 2.24 eller senare. ``arch`` är arkitekturen och motsvarar värdet från :py:func:`sysconfig.get_platform()` på systemet, som i den ”enkla” formen ovan.",
214747241:"Följande äldre taggar stöds fortfarande för bakåtkompatibilitet:",
214747242:"``manylinux1`` stöder glibc 2.5 på arkitekturerna ``x86_64`` och ``i686``.",
214747243:"``manylinux2010`` stöder glibc 2.12 på ``x86_64`` och ``i686``.",
214747244:"``manylinux2014`` stöder glibc 2.17 på ``x86_64``, ``i686``, ``aarch64``, ``armv7l``, ``ppc64``, ``ppc64le`` och ``s390x``.",
214747245:"I allmänhet är distributioner som byggts för äldre versioner av specifikationen framåtkompatibla, vilket innebär att distributioner för ``manylinux1`` bör fortsätta fungera på moderna system. De är inte bakåtkompatibla, vilket innebär att distributioner för ``manylinux2010`` inte förväntas fungera på plattformar som fanns före 2010.",
214747246:"Paketunderhållare bör försöka rikta sig mot den mest kompatibla specifikationen som möjligt. Byggmiljöerna för ``manylinux1`` och ``manylinux2010`` har dock nått slutet av sin livscykel, så dessa avbilder får inte längre säkerhetsuppdateringar.",
214747247:"Följande tabell visar de lägsta versionerna av berörda projekt som stöder de olika ``manylinux``-standarderna:",
214747248:"Verktyg",
214747249:"``manylinux1``",
214747250:"``manylinux2010``",
214747251:"``manylinux2014``",
214747252:"``manylinux_x_y``",
214747253:"``>=8.1.0``",
214747254:"``>=19.0``",
214747255:"``>=19.3``",
214747256:"``>=20.3``",
214747257:"auditwheel",
214747258:"``>=1.0.0``",
214747259:"``>=2.0.0``",
214747260:"``>=3.0.0``",
214747261:"``>=3.3.0`` [#]_",
214747262:"I auditwheel 3.3.0 har endast stöd för ``manylinux_2_24`` lagts till",
214747263:"``musllinux``",
214747264:"Taggfamiljen ``musllinux`` liknar ``manylinux`` men gäller Linux-plattformar som använder C-biblioteket musl_ i stället för glibc, till exempel Alpine Linux. Schemat är :file:`musllinux_{x}_{y}_{arch}` och stöder musl ``x.y`` och senare på arkitekturen ``arch``.",
214747265:"Versionsvärdena för musl kan hämtas genom att köra det delade musl-biblioteket som Python-tolken för närvarande körs på och tolka utdata:",
214747266:"Det finns för närvarande två sätt att hitta platsen för musl-biblioteket som en Python-tolk körs på, antingen med systemkommandot ldd_ eller genom att tolka värdet i avsnittet ``PT_INTERP`` i den körbara filens ELF_-huvud.",
214747267:"macOS använder taggfamiljen ``macosx`` (suffixet ``x`` är en historisk kvarleva från Apples officiella namngivning av macOS). Schemat för kompatibilitetstaggar är :file:`macosx_{x}_{y}_{arch}`, vilket anger att wheel-filen är kompatibel med macOS ``x.y`` eller senare på arkitekturen ``arch``.",
214747268:"För macOS 10 är taggen :file:`macosx_10_{y}_{arch}`, där ``y`` motsvarar underversionsnumret för macOS-utgåvan. För macOS 11 och senare är taggen :file:`macosx_{x}_0_{arch}`, där ``x`` motsvarar huvudversionsnumret för macOS-utgåvan. Enligt de publicerade huvudversionerna av macOS är värdet på ``x`` antingen ``10 <= x <= 15`` eller ``>=26``, då det motsvarar året för macOS-utgåvan. Exempelvis anger ``macosx_11_0_arm64`` kompatibilitet med macOS 11 eller senare.",
214747269:"Binärfiler för macOS kan kompileras för en enda arkitektur eller innehålla stöd för flera arkitekturer i samma binärfil (ibland kallad en ”fet” binärfil). För att ange stöd för en enda arkitektur måste värdet på ``arch`` motsvara värdet från :py:func:`platform.machine()` på systemet. För att ange stöd för flera arkitekturer bör taggen ``arch`` vara en identifierare från följande lista som beskriver de arkitekturer som stöds:",
214747270:"``arch``",
214747271:"Arkitekturer som stöds",
214747272:"``universal2``",
}
wanted=set(translations);current=units('state:empty')
translations={i:t for i,t in translations.items() if i in current}
wanted=set(translations)
audit=[];q=polib.POFile();q.metadata={'Content-Type':'text/plain; charset=UTF-8','Language':'sv'}
for i,t in translations.items():
 if i in (214744586,214744594,214744597):t+=':'
 if 214744511<=i<=214744520:t=t.replace(' ``',': ``',1)
 if i==214744530:t+=':'
 if t.startswith(('Fel. ','Rätt. ')):t=t.replace('. ',': ',1)
 u=current[i]
 assert len(u['source'])==len(u['target'])==1
 if u['target']==[t]:continue
 audit.append(dict(id=i,source=u['source'][0],before=u['target'][0],after=t,state=u['state'],url=u['url']))
 q.append(polib.POEntry(msgctxt=str(i),msgid=u['source'][0],msgstr=t))
q.save(str(out/'delta.po'))
(out/'audit.json').write_text(json.dumps(audit,ensure_ascii=False,indent=2)+'\n')
(out/'text.txt').write_text('\n'.join(x['after'] for x in audit))
codes={}
for name,cmd in {'msgfmt':['msgfmt','--check-format','-o','/dev/null',str(out/'delta.po')],'lint':['l10n-lint','--format','json',str(out/'delta.po')],'hunspell':['hunspell','-d','sv_SE','-l'],'svlang':['svlang','--json','check','--file',str(out/'text.txt')],'svengelska':['svlang','--json','svengelska','--file',str(out/'text.txt')]}.items():
 v=subprocess.run(cmd,input=(out/'text.txt').read_text() if name=='hunspell' else None,text=True,capture_output=True,timeout=90)
 (out/(name+'.out')).write_text(v.stdout);(out/(name+'.err')).write_text(v.stderr);codes[name]=v.returncode
assert codes['msgfmt']==0 and json.loads((out/'lint.out').read_text())['errors']==0,codes
print('Prepared',len(audit),codes,flush=True)
if '--submit' not in sys.argv:sys.exit()
fresh=units('state:empty')
for x in audit:
 u=fresh[x['id']]
 assert u['source']==[x['source']] and u['target']==[x['before']] and u['state']==x['state']
 r=s.patch(x['url'],json={'target':[x['after']],'state':20},timeout=60);r.raise_for_status()
 time.sleep(.15)
time.sleep(2)
wanted={x['id'] for x in audit}
checked=units('state:translated')
for x in audit:
 assert checked[x['id']]['target']==[x['after']],x['id']
(out/'verification.json').write_text(json.dumps(dict(verified=True,count=len(audit),checks=codes),indent=2)+'\n')
print('Verified',len(audit))
