#!/usr/bin/env python3
"""Stage directly source-compared Swedish DDTP revisions from checkpoint 255."""
import fcntl, hashlib, json, time
from ddtp_queue_correct_worker import candidate_sha
from ddtp_workbench_semantic_stage import ROOT, draft, stage, append

SOURCE=ROOT/'DDTP-source-review-255.json'
SOURCE_HASH='21893a782f7d82e1863af42e4d906d3d2cca5554f9e332fcad66b231634a4dd7'
REVIEW={'minuet-data': ('datafiler för Minuet', ['Fri programvara för musikutbildning, omsorgsfullt utformad för att utveckla dina musikaliska färdigheter. Förbättra din förmåga att känna igen intervall, ackord, rytmer och skalor medan du tar del av den fria programvarans möjligheter.', 'Detta paket innehåller datafilerna för Minuet.'], 'Intervall, ackord, rytmer och skalor återges.'), 'numix-gtk-theme': ('modernt platt tema från Numix-projektet', ['Numix är ett modernt platt tema med en kombination av ljusa och mörka element för alla GTK-baserade skrivbordsmiljöer, bland annat GNOME Shell, Unity, MATE och Cinnamon.'], 'GTK och skrivbordsmiljöerna återges.'), 'python3-mupdf': ('Python-bindningar för MuPDF-biblioteket', ['MuPDF är en lättviktig PDF-visare och verktygslåda skriven i portabel C. Den läser också dokument i XPS, OpenXPS och ePub.', 'Detta paket innehåller MuPDF:s Python-bindningar på låg nivå.'], 'Dokumentformat och bindningarnas nivå återges.'), 'yubioath-desktop': ('grafiskt gränssnitt för att visa OATH-koder med en YubiKey', ['Yubico Authenticator är ett grafiskt skrivbordsverktyg för att generera händelsebaserade HOTP- och tidsbaserade TOTP-engångslösenord enligt Open Authentication (OATH), med hjälp av en YubiKey som skyddar de delade hemligheterna.'], 'HOTP, TOTP, OATH och YubiKey återges.'), 'clamsmtp': ('SMTP-proxy för virussökning', ['ClamSMTP är en SMTP-proxydemon som söker efter virus med antivirusprogramvaran ClamAV. Den kan fungera som en traditionell SMTP-proxy med allmänt åtkomliga portar eller som en transparent proxy där routern omdirigerar SMTP-trafik till ClamSMTP.', 'ClamSMTP strävar efter att vara lättviktig, tillförlitlig och enkel i stället för att ha en myriad inställningar. Den är skriven i C utan större beroenden. ClamSMTP utför ingen allmän skräppostfiltrering utan söker bara efter virus.', 'Du behöver inte ha en lokal e-posttransportagent installerad, eftersom servern kan vidarebefordra till en fjärrserver.'], 'ClamAV, proxytyperna och avgränsningen mot skräppostfiltrering återges.'), 'fonts-terminus': ('monospatierat typsnitt, Terminus', ['Detta är ett vektortypsnitt med fast bredd som heter Terminus. Det lämpar sig för terminaler, redigerare med mera. Om du arbetar länge framför en bildskärm, det vill säga mer än åtta timmar, kan du märka att typsnittet minskar tröttheten i ögonen.'], 'Typsnittstyp, användningsområden och tidsangivelse återges.'), 'g++-mingw-w64-i686-posix': ('GNU C++-kompilator för MinGW-w64, Win32/POSIX', ['MinGW-w64 tillhandahåller en utvecklings- och körningsmiljö för 32- och 64-bitars Windows-program (x86 och x64) med Windows API och GNU Compiler Collection (gcc).', 'Detta paket innehåller C++-kompilatorn med stöd för korskompilering till 32-bitars MinGW-w64-mål med POSIX-trådningsmodellen.'], 'Målarkitekturer, Windows API och POSIX-trådning återges.'), 'golang-docker-credential-helpers': ('inbyggda lagringsverktyg för att skydda Docker-inloggningsuppgifter', ['Paketet docker-credential-helpers är en uppsättning program som använder operativsystemets inbyggda lagringsfunktioner för att hålla Dockers inloggningsuppgifter säkra.', 'Detta paket innehåller de körbara kommandoradsprogrammen.'], 'Operativsystemets lagring och kommandoradsprogrammen återges.'), 'heartbeat': ('meddelandeundersystem för Linux med hög tillgänglighet', ['heartbeat är ett meddelandeundersystem för hög tillgänglighet som implementerar hjärtslag via seriell anslutning, UDP och PPP/UDP.', 'Det är ett av de meddelandelager som stöds av klusterresurshanteraren Pacemaker.'], 'Transporterna och Pacemaker återges.'), 'kbruch': ('hjälp för att lära sig bråkräkning i KDE', ['KBruch är ett hjälpmedel för att lära sig räkna med bråk.', 'Detta paket ingår i KDE:s utbildningsmodul.'], 'Bråkräkning och KDE-modul återges.'), 'libcld2-0': ('Compact Language Detector 2, bibliotekspaket', ['Identifierar över 80 språk i UTF-8-text, till stor del utifrån grupper om fyra bokstäver. Innehåller också tabeller för versionen med över 160 språk.', 'Detta är bibliotekspaketet.'], 'Båda språkantalen och UTF-8 återges.'), 'libhtmlparser-java': ('Java-bibliotek för tolkning av HTML', ['HTML Parser är ett Java-bibliotek för att tolka HTML linjärt eller nästlat. Det används främst för omvandling eller extrahering och har filter, besökare, anpassade taggar och lättanvända JavaBeans.', 'De två grundläggande användningsfallen som hanteras av tolken är extrahering och omvandling. Syntes, där HTML-sidor skapas från grunden, hanteras bättre av andra verktyg som ligger närmare datakällan.', 'I allmänhet behöver du kunna skriva kod i programspråket Java för att använda HTMLParser. Vissa exempelprogram tillhandahålls och kan vara användbara som de är, men det är troligare att du behöver eller vill skapa egna program eller ändra de befintliga för att passa din avsedda tillämpning.'], 'Tolkningssätten, användningsfallen och Java-kravet återges.')}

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
