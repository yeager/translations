#!/usr/bin/env python3
"""Stage directly source-compared Swedish DDTP revisions from checkpoint 387."""
import fcntl, hashlib, json, time
from ddtp_queue_correct_worker import candidate_sha
from ddtp_workbench_semantic_stage import ROOT, draft, stage, append

SOURCE=ROOT/'DDTP-source-review-387.json'
SOURCE_HASH='b9ff7d94883650873d3351b781ad4c56a67065465a4d8ae1f79e6e637c0e4b31'
REVIEW={'qml6-module-org-kde-kholidays': ('Bibliotek för helgdagsberäkningar – QML-filer', ['Detta bibliotek tillhandahåller ett C++-API som fastställer helgdagar och andra särskilda händelser för ett geografiskt område.', 'Detta paket innehåller QML-modulen.'], 'Compared holiday API and QML module.'), 'qml6-module-org-kde-layershell': ('Använd Waylands wl-layer-shell-protokoll – QML-modul', ['En Qt-komponent som låter program använda Waylands wl-layer-shell-protokoll.', 'Detta paket innehåller QML-modulen.'], 'Compared Wayland protocol and QML module.'), 'ustreamer': ('Lättviktig och snabb MJPG-HTTP-strömmare', ['µStreamer är en lättviktig och mycket snabb server för att strömma MJPG-video från valfri V4L2-enhet till nätverket. Alla nya webbläsare har inbyggt stöd för detta videoformat, liksom de flesta videospelare såsom mplayer och VLC. µStreamer ingår i Pi-KVM-projektet och är utformat för att strömma VGA- och HDMI-skärmbildsdata från maskinvaran med högsta möjliga upplösning och bildfrekvens.'], 'Compared video formats and Pi-KVM purpose.'), 'wf-recorder': ('Verktyg för skärminspelning i wlroots-baserade kompositorer', ['wf-recorder är ett verktyg för skärminspelning i wlroots-baserade kompositorer, närmare bestämt sådana som stöder wlr-screencopy-v1 och xdg-output.'], 'Compared protocol requirements.'), 'xclicker': ('Snabb grafisk automatisk musklickare för X11-skrivbord', ['XClicker är ett lättanvänt och funktionsrikt program med öppen källkod för automatiska musklick på Linux-skrivbord som använder X11. Det kan ställas in för att klicka upprepade gånger med ett visst intervall, ett visst antal gånger eller på en viss plats.'], 'Compared click interval, count and location.'), 'xfce4-panel-profiles': ('Layouthanterare för Xfce-panelen', ['Xfce Panel Profiles (xfce4-panel-profiles) är ett enkelt program för att hantera layouter för Xfce-panelen. Verktyget gör det möjligt att säkerhetskopiera, återställa, importera och exportera dessa panellayouter.'], 'Compared layout operations.'), 'asciinema': ('Spela in och dela dina terminalsessioner på rätt sätt', ['Glöm program för skärminspelning och suddiga videor. Använd ett lättviktigt, helt textbaserat sätt att spela in terminalsessioner.', 'Detta paket tillhandahåller en kommandoradsinspelare för tjänsten asciinema.org eller en annan instans av asciinema-servern.'], 'Compared text recording and server options.'), 'aspell-pt-pt': ('Europeisk portugisisk ordbok för GNU Aspell', ['Detta paket innehåller alla filer som behövs för att lägga till stöd för europeisk portugisiska i stavningskontrollen GNU Aspell.'], 'Compared language variant and spell checker.'), 'bspwm': ('Fönsterhanterare med binär rumsuppdelning', ['Bspwm är en fönsterhanterare för kakling som representerar fönstren som löven i ett fullständigt binärt träd.'], 'Compared tree representation.'), 'fonts-lohit-taml-classical': ('Lohit Tamil TrueType-typsnitt för tamilisk skrift', ['Detta paket tillhandahåller Lohit Tamil-typsnitt med klassiska glyfer för tamilisk skrift (ta), som främst används i den indiska delstaten Tamil Nadu.'], 'Compared script and regional use.'), 'jitterentropy-rngd': ('Jitter RNG-bakgrundstjänst', ['Med hjälp av Jitter RNG-kärnan tillhandahåller rngd en entropikälla som matar in data i Linux-enheten /dev/random om dess entropi blir låg. Den uppdaterar entropiskattaren för /dev/random så att den nytillförda entropin avblockerar /dev/random.', 'Initieringen av /dev/random med slumptal gör också att /dev/urandom gynnas av den tillförda entropin. Särskilt under uppstart, när Linux har låg entropi, tillhandahåller Jitter RNGd en källa till tillräcklig entropi.'], 'Compared entropy source and device behavior.'), 'kjumpingcube': ('Enkelt taktiskt spel', ['KJumpingcube är ett enkelt taktiskt spel för en eller två spelare som spelas på ett rutnät av numrerade rutor. I varje omgång tävlar spelarna om kontrollen över brädet genom att erövra eller lägga till på en ruta.', 'Detta paket ingår i KDE:s spelmodul.'], 'Compared rules and KDE module.')}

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
   row=draft(dict(raw,status="language_review",local_short=short,local_paragraphs=paragraphs))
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
