from pathlib import Path
import requests,json,subprocess,sys,time,polib
from auth import token
out=Path(__file__).resolve().parent/'pypa-testing-review-20261229';out.mkdir(exist_ok=True)
s=requests.Session();s.headers['Authorization']='Token '+token()
translations={
214744284:'Att testa det utgivna paketet mot nyare eller äldre versioner av beroendena än de som användes när uppströmsprojektet testade utgåvan.',
214744285:'Att testa paketet i en miljö som liknar produktionsmiljön så mycket som möjligt. Det kan upptäcka problem som orsakas av komplicerade samspel mellan olika installerade paket, även paket som ditt paket inte är beroende av men som ändå kan orsaka problem.',
214744286:'Att testa det utgivna paketet mot nyare Python-versioner, även nyare korrigeringsutgåvor, eller mindre testade Python-implementationer som PyPy.',
214744287:'Ibland kan nedströmstester visserligen ge falska positiva resultat eller felrapporter om scenarier som uppströmsprojektet inte vill stödja. Kanske ännu oftare ger de dock tidiga varningar om problem eller hittar svårupptäckta fel som annars skulle drabba uppströmsprojektets användare. Misstag förekommer, men de flesta nedströmspaketerare gör sitt bästa för att kontrollera resultaten en extra gång och hjälpa uppströmsunderhållarna att bedöma och rätta de rapporterade felen.',
214744288:'Det finns flera saker som uppströmsprojekt kan göra för att hjälpa nedströmspaketerare att testa paketen effektivt. Några av förslagen har redan nämnts. Ofta är det förbättringar som gör testsviten tillförlitligare och enklare att använda för alla. Här är några konkreta förslag:',
214744289:'Ta med testfiler och testdata i källdistributionen eller gör dem enkla att hämta separat.',
214744290:'Skriv inte till paketkatalogerna under testningen. Nedströmspaketerare kör ibland tester mot det installerade paketet. Ändringar som görs under testningen och tillfälliga testfiler kan då bli en del av det installerade paketet!',
214744291:'Se till att testsviten fungerar utan nätanslutning. Simulera nätverksinteraktioner med paket som responses_ eller vcrpy_. Om det inte går bör det vara enkelt att stänga av tester som använder internet, till exempel med en markör för pytest_. Använd pytest-socket_ för att kontrollera att testerna fungerar utan nätanslutning. Det gör ofta även dina egna testflöden snabbare och tillförlitligare.',
214744292:'Se till att testerna fungerar utan särskilda förberedelser, eller gör de nödvändiga förberedelserna i testernas fixtures. Utgå aldrig från att det går att ansluta till systemtjänster som databaser. I ett extremfall kan du krascha en tjänst i produktion!',
214744293:'Om paketet har valfria beroenden bör även testerna för dem vara valfria. Hoppa antingen över dem när de nödvändiga paketen saknas eller lägg till markörer som gör dem enkla att välja bort.',
214744294:'Lägg mer allmänt till markörer för tester med särskilda krav. Det kan till exempel gälla stort diskutrymmes- eller minnesbehov, lång körtid eller oförenlighet med parallell testning.',
214744295:'Utgå inte från att testsviten körs med ``-Werror``. Nedströmsprojekten behöver ofta stänga av det eftersom det ger falska positiva resultat, till exempel med nyare versioner av beroenden. Kontrollera varningar med ``pytest.warns()`` i stället för ``pytest.raises()``!',
214744296:'Sträva efter en tillförlitlig och reproducerbar testsvit. Undvik instabila tester och beroenden av specifika plattformsdetaljer, exakta resultat av flyttalsberäkningar eller operationers tidsåtgång. Fuzztestning har sina fördelar, men för fullständighetens skull behövs även fasta testfall.',
214744297:'Dela upp testerna efter syfte och gör det enkelt att hoppa över kategorier som är irrelevanta eller problematiska. Det främsta syftet med nedströmstester är att säkerställa att själva paketet fungerar. Nedströmsprojekten är därför vanligtvis inte intresserade av att kontrollera kodtäckning, kodformatering eller typer, eller att köra prestandatester. Sådana tester kan misslyckas när beroenden uppgraderas eller systemet är belastat utan att själva paketet påverkas.',
214744298:'Om testsviten tar lång tid att köra bör den ha stöd för parallell testning. Nedströmsprojekten underhåller ofta många paket, och det tar lång tid att testa dem alla. pytest-xdist_ kan hjälpa dem att undvika flaskhalsar.',
214744299:'Ge helst stöd för att köra testsviten via ``pytest``. pytest_ har många kommandoradsargument som är till stor hjälp för nedströmsprojekten. De kan enkelt välja bort tester, köra om instabila tester via pytest-rerunfailures_, ange en tidsgräns med pytest-timeout_ så att tester inte hänger sig, eller köra tester parallellt med pytest-xdist_. Testsviten behöver inte vara *skriven* med ``pytest`` för att *köras* med ``pytest``. pytest kan hitta och köra nästan alla testfall som är kompatibla med standardbibliotekets testsökning i ``unittest``.',
214744301:'Många nedströmsprojekt erbjuder stabila utgivningskanaler utöver de ordinarie paketflödena. Syftet är att ge användare med högre stabilitetskrav försiktigare uppgraderingar. Dessa användare föredrar ofta lägre risk för problem framför tillgång till de allra senaste funktionerna.',
214744302:'De exakta reglerna varierar, men ett viktigt kriterium för att ta med en ny paketversion i en stabil utgivningskanal är att den redan har funnits i testkanalen en tid utan kända större regressioner. I Gentoo Linux markeras ett paket till exempel vanligtvis som stabilt efter en månad i testkanalen och efter att det testats mot de versioner av dess beroenden som då är markerade som stabila.',
214744303:'Det finns dock omständigheter som kräver snabbare åtgärder. Om en säkerhetssårbarhet eller ett större fel upptäcks i den version som för närvarande finns i den stabila kanalen måste nedströmsprojektet till exempel lösa det. Då behöver det överväga olika alternativ, till exempel att:',
214744304:'lägga in en ny version i den stabila kanalen tidigare än planerat,',
214744305:'lägga till korrigeringar i den version som redan publicerats,',
214744306:'eller till och med byta till en tidigare utgåva i den stabila kanalen.',
214744307:'Varje alternativ innebär vissa risker och en viss arbetsinsats som paketerarna behöver väga in när de väljer hur de ska gå vidare.',
214744308:'Uppströmsprojekten kan göra en del för att anpassa sitt arbete till stabila utgivningskanaler. Åtgärderna är ofta till nytta även för paketets användare. Här är några konkreta förslag:',
214744309:'Anpassa utgivningsfrekvensen till hur snabbt koden ändras. Paket som sällan ges ut innehåller ofta stora förändringar vid varje utgåva, med högre risk för oavsiktliga regressioner.',
214744310:'Undvik om möjligt att blanda felrättningar och nya funktioner. Om kända felrättningar redan har slagits samman kan du överväga att göra en ny utgåva innan du slår samman funktionsgrenar.',
214744311:'Överväg förhandsutgåvor efter större ändringar så att användare och nedströmsprojekt som vill delta får fler möjligheter att testa.',
214744312:'Om projektet utvecklas mycket intensivt kan du överväga att skapa en eller flera grenar med ett försiktigare urval av incheckningar och ge ut dem separat. Django_ underhåller till exempel för närvarande tre utgivningsgrenar utöver main.',
214744313:'Även om du inte vill underhålla ytterligare grenar permanent kan du överväga extra korrigeringsutgåvor med minimala ändringar jämfört med föregående version, särskilt när en säkerhetssårbarhet upptäcks.',
214744314:'Dela upp ändringarna i avgränsade incheckningar som hanterar ett problem i taget. Då blir det enklare att plocka in ändringar i tidigare utgåvor när det behövs.',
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
