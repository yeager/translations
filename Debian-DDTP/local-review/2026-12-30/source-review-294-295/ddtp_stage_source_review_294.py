#!/usr/bin/env python3
"""Stage directly source-compared Swedish DDTP revisions from checkpoint 294."""
import fcntl, hashlib, json, time
from ddtp_queue_correct_worker import candidate_sha
from ddtp_workbench_semantic_stage import ROOT, draft, stage, append

SOURCE=ROOT/'DDTP-source-review-294.json'
SOURCE_HASH='edafd4d52f2b544f8b5f3490534eb179dbbc8e191da164691c7fbf9cd1900b2b'
REVIEW={'python3-openstacksdk': ('SDK för att bygga program som arbetar med OpenStack – Python 3.x', ['python-openstacksdk är en samling bibliotek för att bygga program som arbetar med OpenStack-moln. Projektet syftar till att erbjuda ett enhetligt och komplett sätt att använda OpenStacks många tjänster, tillsammans med fullständig dokumentation, exempel och verktyg.', 'Detta SDK utvecklas fortfarande aktivt. För att tillhandahålla ett gränssnitt av hög kvalitet kan de API:er som tillhandahålls i denna utgåva skilja sig från dem i framtida utgåvor.', 'Detta paket innehåller Python 3.x-modulen.'], 'Compared API caveat and Python version.'), 'libfltk-gl1.3t64': ('Fast Light Toolkit – stöd för OpenGL-rendering', ['Detta paket innehåller de filer som behövs för att köra program som är dynamiskt länkade mot FLTK:s bindningar för OpenGL-rendering.', 'Fast Light Toolkit (FLTK) är en plattformsoberoende verktygslåda för grafiska användargränssnitt som ursprungligen byggde på libForms.'], 'Compared rendering bindings and toolkit origin.'), 'libmikmod-dev': ('Portabelt ljudbibliotek – utvecklingsfiler', ['Detta bibliotek kan spela upp både ljudsamplingar och modulfiler och skrevs ursprungligen av Jean-Paul Mikkers (MikMak) för DOS. Det har sedan dess bearbetats av många och körs nu på många Unix-varianter.', 'Det stöder OSS-, ALSA-, SDL- och PulseAudio-utmatning och kan även skriva till disk i råformat, WAV och AIFF. Format som stöds är bland annat mod, stm, s3m, mtm, xm och it.', 'Detta paket innehåller de symboliska länkar, huvudfiler och objektfiler som behövs för att kompilera och länka program som använder libmikmod.'], 'Compared audio formats, backends and development files.'), 'knights': ('Schackgränssnitt för KDE-plattformen', ['Knights strävar efter att vara en komplett schackresurs på datorn. Det är utformat för att vara lättillgängligt för nya schackspelare och användbart för stormästare. För närvarande kan du spela mot andra människor eller mot datorn med en motor som gnuchess.'], 'Compared player modes and engine.'), 'libblkio1': ('Bibliotek för blockenhets-I/O (körningsfiler)', ['libblkio är ett bibliotek för högpresterande I/O till blockenheter med stöd för enheter med flera köer. Ett C-API tillhandahålls så att program kan använda biblioteket från de flesta programmeringsspråk.', 'Detta paket tillhandahåller det delade biblioteket för libblkio.'], 'Compared multi-queue support and C API.'), 'libimager-perl': ('Perl-tillägg för att skapa 24-bitarsbilder', ['Imager är en modul för att skapa och ändra bilder. Den kan läsa och skriva olika bildformat, rita enkla former som linjer och polygoner, blanda flera bilder på olika sätt, skala, beskära och återge text med mera.', 'Imager har också hjälpfunktioner för bland annat konvertering av färgrymder (från RGB till HSV och tillbaka).'], 'Compared image operations and color conversion.'), 'libsexplib0-ocaml': ('Bibliotek för S-uttryck (körningstid)', ['En del av Jane Streets Core-bibliotek. Core är en samling bibliotek som utgör ett alternativ för industriellt bruk till OCaml:s standardbibliotek och som utvecklades av Jane Street, den största industriella användaren av OCaml.', 'Detta paket innehåller körningsfiler.'], 'Compared project attribution and runtime files.'), 'libx265-dev': ('Kodare för H.265/HEVC-videoströmmar (utvecklingsfiler)', ['libx265 är ett kodningsbibliotek för att skapa H.265/High Efficiency Video Coding (HEVC)-videoströmmar.', 'Detta är utvecklingspaketet som innehåller huvudfiler och bibliotek för libx265.'], 'Compared codec name and development files.'), 'node-get-stream': ('Hämta en ström som en sträng, buffert eller matris', ['Detta paket omvandlar en ström (ett kontinuerligt dataflöde som exempelvis tas emot över internet) till en sträng (en linjär följd av tecken), en buffert (en linjär följd av byte) eller en matris.', 'Node.js är en händelsebaserad JavaScript-motor på serversidan.'], 'Compared stream conversion and output types.'), 'node-mimic-fn': ('Låt en funktion efterlikna en annan', ['Node.js är en händelsebaserad JavaScript-motor på serversidan.'], 'Compared short and long descriptions.'), 'python3-gpxpy': ('Bibliotek för att tolka GPX-filer och bearbeta GPS-spår (Python 3)', ['gpxpy är ett enkelt Python-bibliotek för att tolka och bearbeta GPX-filer. GPX är ett XML-baserat format för GPS-spår.', 'Biblioteket innehåller också hjälpfunktioner som används vid hantering av GPX-filer men som kan användas separat, exempelvis enkla funktioner för att beräkna geografiska koordinater.', 'Detta paket innehåller Python 3-versionen.'], 'Compared GPX format, utilities and version.'), 'python3-sshtunnel': ('SSH-tunnlar till fjärrserver', ['Python-modulen sshtunnel fungerar genom att öppna en SSH-anslutning för portvidarebefordran i bakgrunden med hjälp av trådar.'], 'Compared background port forwarding description.'), 'consolation': ('Stöd för pekare och kopiera och klistra in i Linux-konsolen', ['Detta paket ger Linux-konsolen stöd för att kopiera och klistra in samt rulla.', 'Det bygger på biblioteket libinput och stöder alla pekarenheter och inställningar som biblioteket tillhandahåller.'], 'Compared scrolling and libinput support.'), 'dh-golang': ('Debhelper-tillägg för paketering av program skrivna i Go (golang)', ['dh-golang tillhandahåller ett sekvenstillägg för debhelper med namnet "golang", en byggsystemmodul med namnet "golang" och ett kommando som heter dh_golang.', 'Byggsystemet för golang i debhelper är utformat för att göra paketering av program skrivna i Go mycket enkel.'], 'Compared debhelper sequence, module and command.')}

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
