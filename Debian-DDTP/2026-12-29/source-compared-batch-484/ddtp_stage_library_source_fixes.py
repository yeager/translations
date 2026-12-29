#!/usr/bin/env python3
"""Stage directly compared Swedish descriptions for the next local workbench."""
import fcntl
import json
import textwrap
import time
from ddtp_package_flags import flag
from ddtp_queue_correct_worker import candidate_sha, sha
from ddtp_workbench_semantic_stage import ROOT, EVIDENCE, LOG, draft, stage, append

FIXES = {
    'libhamlib-utils': (
        'Verktyg för radiostyrningsbiblioteket hamlib',
        ['De flesta moderna amatörradiosändtagare kan styras externt via ett datorgränssnitt. Styrkommandona är dock inte alltid enhetliga inom en tillverkares produktserie, och olika tillverkares produktserier skiljer sig mycket åt.',
         'Biblioteket löser problemet genom ett standardiserat programmeringsgränssnitt som program kan använda. Det översätter anropen till lämpliga kommandon för den radio som används.',
         'Paketet tillhandahåller kommandoradsverktyg för att testa hamlib och styra sändtagare när mer avancerade verktyg saknas: ampctl ampctld rigctl rigctlcom rigctld rigmem rigsmtr rigswr rotctl rotctld'],
        'Styrgränssnittet och samtliga verktygsnamn har jämförts med källan.'),
    'musl-dev': (
        'Utvecklingsfiler för C-standardbiblioteket',
        ['musl är lättviktigt, snabbt, enkelt och fritt och strävar efter att följa standarderna och vara säkert.',
         'Paketet innehåller de statiska biblioteken och headerfilerna.',
         'Det innehåller också filen specs och ett omslagsskript för gcc för korskompilering. Installera paketet musl-tools för det inhemska skriptet musl-gcc.'],
        'Bibliotek, headerfiler, specs och musl-tools återges enligt källan.'),
    'virgl-server': (
        'VirGL, virtuell OpenGL-renderare – värdens binärfiler',
        ['Virgil är ett forskningsprojekt som undersöker möjligheten att skapa en virtuell 3D-GPU för virtuella maskiner i QEMU. Den låter gästens operativsystem utnyttja värdens GPU för att accelerera 3D-rendering. Målet är att gästens GPU ska vara helt oberoende av värdens GPU.',
         'Detta paket innehåller de binärfiler på värdsidan som ritar den virtuella grafiken på skärmen.'],
        'Förhållandet mellan värd och gäst samt GPU och QEMU har kontrollerats.'),
    'handbrake-cli': (
        'Mångsidigt verktyg för DVD-rippning och videokodning (kommandorad)',
        ['HandBrake är ett mångsidigt och lättanvänt verktyg för att konvertera DVD-skivor och andra videor till formaten H.264, XViD eller Ogg. Det är särskilt användbart för att skapa videor som är kompatibla med bärbara videoenheter som Apple iPod/iPhone eller Sony PSP.',
         'Detta paket innehåller kommandoradsversionen HandBrakeCLI.'],
        'Format, enheter och kommandoradsnamn har jämförts med källan.'),
    'libesmtp6': (
        'SMTP-klientbiblioteket LibESMTP',
        ['LibESMTP är ett bibliotek för att skicka e-post med SMTP till en förkonfigurerad e-posttransportagent (MTA), till exempel Exim. Det kan användas som en del av en e-postanvändaragent (MUA) eller ett annat program som behöver skicka e-post utan att e-posthantering är dess huvudsakliga uppgift.'],
        'Posting betyder här att skicka e-post. MTA och MUA skiljs åt.'),
    'libparams-classify-perl': (
        'Perl-modul för klassificering av argumenttyper',
        ['Params::Classify tillhandahåller olika funktioner för typkontroll. De är avsedda för funktioner som, till skillnad från det mesta av Perl-koden, behöver veta vilken typ av data de arbetar med. Vissa funktioner vill till exempel bete sig olika beroende på argumentens typ, som överlagrade funktioner i C++.',
         'Funktionerna tillhandahåller bara typklassificering och upprätthåller inga typbegränsningar. Sådan kontroll kan byggas med klassificeringsfunktionerna, men se även libparams-validate-perl.'],
        'Modulnamnet Params::Classify och skillnaden mellan klassificering och typbegränsning har kontrollerats.'),
    'network-manager-strongswan': (
        'Ramverk för nätverkshantering (strongSwan-insticksmodul)',
        ['NetworkManager försöker alltid hålla en aktiv nätverksanslutning tillgänglig. Det är främst avsett för bärbara datorer där det gör det enkelt att växla mellan lokala trådlösa nätverk. Det är också användbart på stationära datorer med flera gränssnitt att välja mellan. Det är inte avsett för servrar.',
         'Paketet tillhandahåller en VPN-insticksmodul för strongSwan som ger enkel åtkomst till IKEv2/IPsec-VPN.'],
        'Produktnamnet strongSwan har återställts och användningsområdet jämförts med källan.'),
    'libeeze1': (
        'EFL-funktioner för enhetshantering via udev',
        ['Eeze är ett bibliotek för att hantera enheter via udev med ett enkelt och snabbt API. Det kommunicerar direkt med libudev och undviker mellanliggande daemons som udisks/upower eller hal. Därmed kan det hämta enhetsinformation så snart systemet känner till den.',
         'Detta är en del av Enlightenment Foundation Libraries (EFL).'],
        'EFL:s namn, libudev och mellanliggande daemons har återgetts enligt källan.'),
    'libosgi-core-java': (
        'Java-API för OSGi – kärnmodul',
        ['OSGi, som står för Open Services Gateway initiative framework, är ett modulsystem och en tjänsteplattform för programmeringsspråket Java.',
         'Paketet innehåller OSGi Core-modulen.'],
        'OSGi:s namn och dess funktion som modulsystem och tjänsteplattform har kontrollerats.'),
    'python3-vtk9': (
        'Python-bindningar för VTK',
        ['Visualization Toolkit (VTK) är ett system med öppen källkod för 3D-datorgrafik, bildbehandling och visualisering.',
         'Paketet tillhandahåller bindningarna för Python 3.'],
        'VTK:s namn och de tre användningsområdena samt Python-versionen har kontrollerats.'),
}

def main():
    with (ROOT / '.ddtp-workbench-stage.lock').open('a') as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        staged = {r['package'] for r in json.loads(EVIDENCE.read_text())}
        found = {}
        for path in sorted(ROOT.glob('DDTP-review-workbench-*.json'),
                           key=lambda p: p.stat().st_mtime, reverse=True):
            for raw in json.loads(path.read_text()):
                name = raw.get('package')
                if name in FIXES and name not in staged and name not in found:
                    row = draft(raw)
                    if row:
                        found[name] = (row, path.name)
        jobs = []
        for name, (short, paras, note) in FIXES.items():
            if name in staged or name not in found:
                continue
            old, origin = found[name]
            if sha(old['original_short'], old['original_long']) != old['source_sha256']:
                raise ValueError(name + ': source mismatch')
            long = '\n .\n'.join(textwrap.fill(p, 79, initial_indent=' ',
                    subsequent_indent=' ', break_long_words=False, break_on_hyphens=False)
                    for p in paras)
            row = dict(old, candidate_short=short, candidate_long=long)
            if candidate_sha(row) != candidate_sha(old):
                flag(name, 'manual_hold', 'Superseded by direct source comparison.',
                     old['source_sha256'], candidate_sha(old))
            entry = dict(package=name, source_sha256=row['source_sha256'],
                candidate_sha256=candidate_sha(row), item=row, status='compared',
                protocol='local-assistant-source-v1', manual_note=note,
                origin=origin, compared_at=time.time(), timestamp=time.time())
            jobs.append((row, entry))
        if jobs:
            stage(jobs)
            for _, entry in jobs:
                append(entry)
        print('Source-compared drafts processed', len(jobs))

if __name__ == '__main__':
    main()
