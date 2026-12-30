#!/usr/bin/env python3
"""Stage directly source-compared Swedish DDTP revisions from checkpoint 227."""
import fcntl, hashlib, json, time
from ddtp_queue_correct_worker import candidate_sha
from ddtp_workbench_semantic_stage import ROOT, draft, stage, append

SOURCE=ROOT/'DDTP-source-review-227.json'
SOURCE_HASH='a995ebb7a6c1b19201415b218534b63400e23ced87d4099f71563b150184d27c'
REVIEW={'wayvnc': ('VNC-server för wlroots-baserade Wayland-kompositorer', ['Den ansluter till en pågående Wayland-session, skapar virtuella inmatningsenheter och tillgängliggör en enda bildskärm via RFB-protokollet. Wayland-sessionen kan vara utan bildskärm, så wayvnc kan även köras utan en ansluten fysisk bildskärm.'], 'Sessionstyp, RFB och stöd utan fysisk bildskärm återges.'), 'artikulate': ('program för språkinlärning', ['Artikulate är ett språkinlärningsprogram som hjälper användare att förbättra sitt uttal på olika språk. Det ingår i KDE Education-projektet.', 'Detta paket innehåller huvudprogrammet Artikulate.'], 'Programsyfte och projekttillhörighet återges.'), 'libwxsqlite3-3.2-0t64': ('C++-omslag för SQLite3 för program baserade på wxWidgets', ['wxSQLite3 är ett C++-omslag för databasen SQLite 3.x, som är allmän egendom, och är särskilt utformat för program baserade på biblioteket wxWidgets 3.0.', 'wxSQLite3 försöker inte dölja den underliggande databasen. Tvärtom stöds nästan alla särskilda funktioner i den aktuella versionen SQLite3 3.7.4, exempelvis att skapa användardefinierade skalära funktioner eller aggregatfunktioner.', 'Detta paket tillhandahåller de delade biblioteken för användning med wxWidgets 3.0.'], 'Versionsnummer och databasfunktioner bevaras.'), 'python3-django-picklefield': ('fält för serialiserade objekt i Django (Python 3-version)', ['django-picklefield tillhandahåller en implementation av ett fält för pickle-serialiserade objekt i Django. Sådana fält kan innehålla alla objekt som kan serialiseras med pickle.', 'Det är användbart för att lagra nästan vad som helst i databasen när det saknas ett lämpligt fält för ändamålet. PickledObjectField är databasoberoende och bör fungera med alla databasmotorer. Du kan skicka in valfritt Python-objekt så konverteras det automatiskt i bakgrunden. Du behöver aldrig själv serialisera eller deserialisera något med pickle.', 'Detta paket innehåller versionen av biblioteket för Python 3.'], 'Fältnamn, serialisering och databasoberoende återges.'), 'geeqie-common': ('datafiler för Geeqie', ['Geeqie är en bläddrare för grafikfiler som visar dem med ett enkelt klick. Det har stöd för miniatyrbilder, zoomning, filtrering och externa redigerare.', 'Detta paket innehåller datafiler för Geeqie, exempelvis dokumentation och översättningar.'], 'Funktioner och datafiler återges.'), 'python3-dropbox': ('officiell klient för Dropbox API (Python 3-version)', ['Ett Python-SDK för integrering med Dropbox API v2. Du behöver skapa en Dropbox-applikation för att göra API-anrop. Alla anrop måste göras med en OAuth 2-åtkomsttoken. När du har skapat en applikation kan du komma igång genom att gå till dess konsol och generera en åtkomsttoken för ditt eget Dropbox-konto.', 'Detta paket innehåller versionen av biblioteket för Python 3.'], 'API-version och autentiseringskrav återges.'), 'libmath-round-perl': ('Perl-tillägg för avrundning av tal', ['Math::Round tillhandahåller funktioner som avrundar tal på olika sätt.'], 'Modulnamn och funktion återges.'), 'libmission-control-plugins0t64': ('hanteringsdemon för Telepathy (bibliotek för insticksmoduler)', ['Telepathy Mission Control 5 är en kontohanterare och kanalväxlare för Telepathy-ramverket. Detta paket innehåller ett bibliotek som insticksmoduler för Mission Control måste länkas mot.'], 'Roller och länkningsberoende återges.'), 'bladerf': ('Nuand bladeRF-enhet för programvarudefinierad radio (verktyg)', ['Nuand bladeRF är ett system för programvarudefinierad radio (SDR) med öppen källkod. Det består av en RF-sändtagare, en fältprogrammerbar grindmatris (FPGA), en mikrostyrenhet som driver ett USB 3.0-gränssnitt samt en uppsättning värdbibliotek och drivrutiner för kommunikation med enheten.', 'Detta paket tillhandahåller kommandoradsverktyg för att styra bladeRF.'], 'Komponenter och paketets roll återges.'), 'libsunflow-java': ('renderingssystem för fotorealistisk bildsyntes', ['Sunflow är ett renderingssystem med öppen källkod för fotorealistisk bildsyntes. Det är skrivet i Java och bygger på en flexibel kärna för strålspårning och en utbyggbar objektorienterad design. Det skapades som ett ramverk för experiment med algoritmer för global belysning och nya modeller för ytskuggning.'], 'Teknikerna och ramverkets syfte återges.'), 'node-js-cookie': ('lättviktigt JavaScript-API för kakor', ['JS-Cookie är ett enkelt och lättviktigt JavaScript-API för hantering av kakor. Det stöder JSON-data, egna kodningar och standardiserade JavaScript-modulläsare.', 'Node.js är en händelsebaserad JavaScript-motor på serversidan.'], 'API-funktioner och Node.js beskrivs.'), 'nomacs': ('bildvisare med stöd för synkronisering av flera instanser', ['nomacs är en fri bildvisare för Windows och Linux som licensieras under GNU General Public License v3. nomacs är litet, snabbt och kan hantera de vanligaste bildformaten. Det går också att synkronisera flera bildvisare som körs på samma dator eller via ett lokalt nätverk (LAN). Det gör det möjligt att jämföra bilder och upptäcka skillnader, exempelvis mellan arkitekters ritningar för att följa arbetets utveckling.'], 'Licens, plattformar och synkronisering återges.')}

def main():
 if hashlib.sha256(SOURCE.read_bytes()).hexdigest()!=SOURCE_HASH:
  raise ValueError('Reviewed snapshot changed')
 with (ROOT/'.ddtp-workbench-stage.lock').open('a') as lock:
  fcntl.flock(lock,fcntl.LOCK_EX)
  staged={r['package'] for r in json.loads((ROOT/'DDTP-separate-language-reviews.json').read_text())}
  jobs=[]
  for raw in json.loads(SOURCE.read_text()):
   name=raw['package']
   if name not in REVIEW or name in staged:continue
   short,paragraphs,note=REVIEW[name]
   row=draft(dict(raw,local_short=short,local_paragraphs=paragraphs))
   if not row:
    print(name,'held by draft checks',flush=True)
    continue
   entry=dict(package=name,source_sha256=row['source_sha256'],candidate_sha256=candidate_sha(row),
      item=row,status='compared',protocol='local-assistant-source-v1',
      manual_note='Assistentens direkta källjämförelse. '+note,
      compared_at=time.time(),timestamp=time.time())
   jobs.append((row,entry))
  if jobs:
   stage(jobs)
   for _,entry in jobs:append(entry)
  print('Source-compared candidates processed',len(jobs),flush=True)

if __name__=='__main__':main()
