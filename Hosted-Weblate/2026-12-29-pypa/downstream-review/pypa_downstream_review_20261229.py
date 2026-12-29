from pathlib import Path
import requests,json,subprocess,sys,time,polib
from auth import token
out=Path(__file__).resolve().parent/'pypa-downstream-review-20261229';out.mkdir(exist_ok=True)
s=requests.Session();s.headers['Authorization']='Token '+token()
translations={
214744226:'En god relation mellan programvarans underhållare och nedströmspaketerarna kan vara till nytta för båda. Nedströmsprojekten delar ofta gärna med sig av erfarenheter, tid och maskinvara för att förbättra ditt paket. Ibland har de bättre insyn i hur paketet används i praktiken och kan ge information om dess relationer till andra paket som annars skulle vara mycket tidskrävande att få fram. Paketerarna kan ofta hitta fel innan användarna stöter på dem i produktion, ge bra felrapporter och när det är möjligt tillhandahålla korrigeringar. De arbetar till exempel regelbundet med att åtgärda kompatibilitetsproblem i paketen de distribuerar när en ny Python-version släpps.',
214744227:'Observera att nedströmsbyggen omfattar både distribution av binärfiler och byggen från källkod på användarnas system, till exempel i distributioner som främst bygger från källkod, som Gentoo Linux.',
214744231:'Att kunna granska källkoden för alla paket.',
214744232:'Att kunna köra hela testsviten och bygga dokumentationen.',
214744233:'Att enkelt kunna tillämpa korrigeringar, inklusive att föra tillbaka incheckningar från projektets kodförråd till äldre versioner och skicka korrigeringar till projektet.',
214744234:'Att kunna bygga för en viss plattform som uppströmsprojektets byggen inte täcker.',
214744235:'Att kunna bygga mot specifika versioner av systembibliotek.',
214744236:'Att ha en enhetlig byggprocess för alla Python-paket.',
214744237:'Det går oftast att bygga paket från ett Git-förråd, men det finns några viktiga skäl att i stället tillhandahålla en statisk arkivfil:',
214744238:'Att hämta en enda fil är ofta effektivare och tillförlitligare och har bättre stöd än till exempel att klona ett Git-förråd. Det kan hjälpa användare med dålig internetanslutning.',
214744239:'Nedströmsprojekten använder ofta kontrollsummor för att verifiera källfilernas äkthet vid senare byggen. Det kräver att filerna förblir bitvis identiska över tid. Automatiskt skapade Git-arkiv garanterar till exempel inte detta, eftersom komprimerade data kan ändras om gzip uppgraderas på servern.',
214744240:'Arkivfiler kan speglas, vilket minskar bandbreddsanvändningen både uppströms och nedströms. Själva byggena kan sedan köras i miljöer bakom en brandvägg eller utan nätanslutning, där endast källfiler från den lokala spegeln eller tidigare distribuerade filer är tillgängliga.',
214744241:'Genom att uttryckligen publicera arkivfiler kan man se till att alla beroenden av versionshanteringssystemets metadata hanteras när källkodsarkivet skapas. Automatiskt skapade Git-arkiv saknar till exempel information om alla taggar, vilket kan leda till felaktiga versionsuppgifter i byggena.',
214744243:'Helst bör **ett källkodsarkiv som publiceras på PyPI innehålla alla filer från paketets Git-förråd** som behövs för att bygga själva paketet, köra dess testsvit, bygga och installera dess dokumentation samt andra filer som kan vara användbara för slutanvändarna, till exempel kompletteringsfiler för skal och stödfiler för textredigerare.',
214744244:'Den här punkten gäller bara filer som tillhör själva paketet. Nedströmspaketeringen installerar, precis som Pythons pakethanterare, de Python-beroenden, systemverktyg och externa bibliotek som paketet och dess byggskript behöver. Filer som listar dessa beroenden, till exempel ``requirements*.txt``, bör dock också ingå. Då kan nedströmsprojekten avgöra vilka beroenden som behövs och kontrollera om de har ändrats.',
214744245:'Vissa projekt har invändningar mot att Pythons pakethanterare använder källdistributioner från PyPI. De vill inte göra dem större med filer som verktygen inte använder, eller så vill de inte alls publicera källdistributioner eftersom de möjliggör en problematisk eller helt obrukbar reservlösning där projektet byggs från källkod. En bra kompromiss kan då vara att publicera ett separat källkodsarkiv någon annanstans för nedströmsbruk, till exempel genom att bifoga det till en GitHub-utgåva. Stora filer, såsom testdata, kan också läggas i separata arkiv.',
214744246:'Vissa projekt, till exempel NumPy_, väljer å andra sidan att inkludera tester i de installerade paketen. Det gör att användarna kan köra tester efter installationen, till exempel för att kontrollera om ett uppgraderat beroende har orsakat regressioner. Ett annat alternativ är att lägga tester eller testdata i ett separat Python-paket. Projektet cryptography_ valde den lösningen och lade de stora testvektorerna i paketet cryptography-vectors_.',
214744247:'En bra idé är att använda källdistributionen i utgivningsflödet. Verktyget :ref:`build` gör precis det genom att först bygga en källdistribution och sedan använda den för att bygga en wheel-fil. Det säkerställer att källdistributionen fungerar och inte råkar installera färre filer än de officiella wheel-filerna.',
214744248:'Helst bör du också använda källdistributionen för att köra tester, bygga dokumentation och så vidare, eller lägga till särskilda tester som säkerställer att alla nödvändiga filer kom med. Det kräver förstås mer arbete, så det går bra att avstå. Nedströmspaketerarna rapporterar snabbt eventuella saknade filer.',
214744250:'Nedströmsbyggen körs ofta i isolerade miljöer utan internetåtkomst. Paketets källfiler packas upp i miljön och alla nödvändiga beroenden installeras.',
214744251:'Även när så inte är fallet och du har varit tillräckligt noggrann med att verifiera hämtningarnas äkthet avråds det från att använda internet av flera skäl:',
}
audit=[];q=polib.POFile();q.metadata={'Content-Type':'text/plain; charset=UTF-8','Language':'sv'}
for i,t in translations.items():
 if t.startswith(('Fel. ','Rätt. ')):t=t.replace('. ',': ',1)
 r=s.get(f'https://hosted.weblate.org/api/units/{i}/',timeout=60);r.raise_for_status();u=r.json()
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
for x in audit:
 r=s.get(x['url'],timeout=60);r.raise_for_status();u=r.json()
 assert u['source']==[x['source']] and u['target']==[x['before']] and u['state']==x['state']
 r=s.patch(x['url'],json={'target':[x['after']],'state':20},timeout=60);r.raise_for_status()
time.sleep(2)
for x in audit:
 r=s.get(x['url'],timeout=60);r.raise_for_status();assert r.json()['target']==[x['after']]
(out/'verification.json').write_text(json.dumps(dict(verified=True,count=len(audit),checks=codes),indent=2)+'\n')
print('Verified',len(audit))
