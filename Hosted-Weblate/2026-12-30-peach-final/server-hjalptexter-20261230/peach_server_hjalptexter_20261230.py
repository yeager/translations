from pathlib import Path
import requests,json,subprocess,time,polib
from auth import token
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry
out=Path(__file__).resolve().parent/'peach-server-hjalptexter-20261230';out.mkdir(exist_ok=True)
s=requests.Session();s.headers.update({'Authorization':'Token '+token(),'Cache-Control':'no-cache'})
s.mount('https://',HTTPAdapter(max_retries=Retry(total=10,backoff_factor=1,status_forcelist=[429,502,503,504],allowed_methods={'GET','PATCH'},respect_retry_after_header=True)))
fix={238907772: 'Peach lagrar databasen, omslagen, förhandsvisningarna och cachen här. En stor samling kan ta tiotals GB. Om systemdisken har ont om utrymme kan du välja en katalog på en annan disk. Du kan också flytta den senare på inställningssidan.', 238907790: 'Lägg till en katalog som enheten där Peach körs kan läsa under Inställningar → Mediebibliotek och import. Med Docker använder du sökvägen i behållaren. Öppna sedan Hantera → Datahantering → Skanning och hämtning för att synkronisera. För nya filer kan du välja ”Synkronisera nya filer”.', 238907791: 'Öppna ”Peach-konfiguration” från hanteringsmenyn eller inställningsfönstret. Mediekataloger finns under ”Mediebibliotek och import”, källor och inloggning under ”Källor och prenumerationer” samt lyssningsport och Peach-proxy under ”Nätverk och åtkomst”. På skrivbordet gör du inställningarna på datorn där Peach körs.', 238907792: 'Kontrollera att enheten där Peach körs fortfarande kan läsa videofilerna. Granska omkodningsmetod och kvalitetsgräns under Inställningar → Mediebibliotek och import → Videouppspelning. Om maskinvaruomkodning misslyckas kan du prova programvaruomkodning.', 238907801: 'Kontrollera den faktiska datakatalogen under Inställningar → Underhåll → Diskanvändning. Behåll katalogen vid uppgradering och använd Peachs migreringsfunktion när du flyttar den. I Docker ska du bevara den beständiga volymen /data. Mediamonteringen på /media är separat. En säkerhetskopia av databasen och en kopia av hela datakatalogen täcker olika innehåll. Vid byte av enhet eller flytt ska du behålla hela datakatalogen.', 238907802: 'Montera molnlagringen som en katalog som Peach kan läsa, exempelvis med CloudDrive2. Ange sedan mediekatalogen i Peach. SMB-delningar på en NAS kan också användas som mediekälla. I Docker anger du sökvägen i behållaren. Dynamiska monteringar i CloudDrive2 kräver stöd för monteringspropagering i Linux på värddatorn.', 238907795: 'Välj systemproxy, direktanslutning eller egen proxy under Inställningar → Nätverk och åtkomst → Peach-proxy. Kontrollera åtkomsten från enheten där Peach körs. En källa kan åsidosätta proxyn med en direktanslutning. Kontrollera anslutning och inloggning under Källor och prenumerationer. Om källan begränsar anropen ska du vänta innan du försöker igen med ofärdiga objekt.', 238907806: 'Om sidofältet syns men videoytan är tom ska du byta till Alla bibliotek och rensa filtren. Om videorna fortfarande saknas ska du kontrollera mediekatalogerna och importresultaten under Hantera → Datahantering → Skanning och hämtning. Om även sidofältet saknas ska du uppdatera en gång och spara en skärmbild eller ett felmeddelande om problemet kvarstår.', 238907803: '- **Installationen eller starten misslyckas.** Kontrollera att paketet matchar operativsystemet och arkitekturen och spara hela felmeddelandet. För den portabla Windows-ZIP-filen ska du packa upp hela Peach-katalogen innan du kör `Peach.exe`. Om en Docker-behållare inte startar ska du kontrollera startloggarna.\n- **En video kan inte spelas upp.** Bekräfta att enheten där Peach körs kan läsa originalfilen och jämför sedan med en video som går att spela upp. Om omkodning behövs ska du kontrollera FFmpeg och omkodningsmetoden under Mediebibliotek och import → Videouppspelning. Prova programvaruomkodning om maskinvaruomkodning misslyckas.'}
a=[];q=polib.POFile();q.metadata={'Content-Type':'text/plain; charset=UTF-8','Language':'sv'}
for i,t in fix.items():
 r=s.get(f'https://hosted.weblate.org/api/units/{i}/',timeout=60);r.raise_for_status();u=r.json();assert u['state']==20
 a.append(dict(id=i,source=u['source'][0],before=u['target'][0],after=t,url=u['url'],state=u['state']))
 q.append(polib.POEntry(msgctxt=str(i),msgid=u['source'][0],msgstr=t))
q.save(str(out/'delta.po'))
(out/'audit.json').write_text(json.dumps(a,ensure_ascii=False,indent=2)+'\n')
(out/'text.txt').write_text('\n'.join(x['after'] for x in a))
codes={}
for name,cmd in {'msgfmt':['msgfmt','--check-format','-o','/dev/null',str(out/'delta.po')],'lint':['l10n-lint','--format','json',str(out/'delta.po')],'hunspell':['hunspell','-d','sv_SE','-l'],'svlang':['svlang','--json','check','--file',str(out/'text.txt')],'svengelska':['svlang','--json','svengelska','--file',str(out/'text.txt')]}.items():
 v=subprocess.run(cmd,input=(out/'text.txt').read_text() if name=='hunspell' else None,text=True,capture_output=True,timeout=90)
 (out/(name+'.out')).write_text(v.stdout);(out/(name+'.err')).write_text(v.stderr);codes[name]=v.returncode
assert codes['msgfmt']==0 and json.loads((out/'lint.out').read_text())['errors']==0,codes
for x in a:
 r=s.get(x['url'],timeout=60);r.raise_for_status();assert r.json()['target']==[x['before']]
 r=s.patch(x['url'],json={'target':[x['after']],'state':20},timeout=60);r.raise_for_status()
 r=s.get(x['url'],timeout=60);r.raise_for_status();assert r.json()['target']==[x['after']]
 time.sleep(.15)
(out/'verification.json').write_text(json.dumps(dict(verified=True,count=len(a),checks=codes),indent=2)+'\n')
print('Verified',len(a),codes)
