#!/usr/bin/env python3
"""Stage two source-compared fixes for rejected local drafts."""
import fcntl
import hashlib
import json
import os
import shutil
import subprocess
import sys
import tempfile
import textwrap
from pathlib import Path
from ddtp_autonomous_intake import write_json
from ddtp_queue_correct_worker import candidate_sha, sha
from ddtp_send_parallel import validate
from ddtp_structure_gate import structure_issues
from ddtp_surface_language import issues

ROOT = Path(__file__).resolve().parent
TEXT = {
 'firebird3.0-server-core': (
  'Kärnan i Firebirds databasmotor',
  ' Firebirds databasmotor och stödbibliotek. Paketet krävs för inbäddad\n åtkomst utan server till lokala databaser med verktygen i firebird3.0-utils\n eller andra binärfiler som länkar mot Firebirds klientbibliotek,\n libfbclient2.\n .\n Återstående binärfiler som behövs för att köra en fullfjädrad, fjärråtkomlig\n Firebird-server finns i paketet firebird3.0-server.',
  'Compared embedded access, client library and server package boundaries.'),
 'python3-paho-mqtt': (
  'MQTT-klientklass (Python 3)',
  ' Koden tillhandahåller en klientklass som gör att program kan ansluta till\n en MQTT-mäklare för att publicera meddelanden och prenumerera på ämnen för\n att ta emot publicerade meddelanden. Den erbjuder också hjälpfunktioner som\n gör det enkelt att publicera enstaka meddelanden till en MQTT-server.\n .\n MQTT är ett kommunikationsprotokoll för maskin-till-maskin-kommunikation\n (M2M) och ”sakernas internet”. Det är utformat som en mycket lätt transport\n för publicering och prenumeration av meddelanden och är användbart vid\n anslutningar till avlägsna platser där liten kodstorlek krävs eller där\n nätverksbandbredden är begränsad.\n .\n Detta är Python 3-versionen av paketet.',
  'Compared MQTT publishing, subscriptions and low-bandwidth use.'),
 'binutils-gold': (
  'Gold-länkare för ELF (utfasad)',
  ' Gold är tänkt att ha fullständigt stöd för ELF och köras så snabbt som\n möjligt på moderna system. Vid normal användning ersätter den den äldre\n GNU-länkaren utan ändringar.\n .\n VARNING: gold håller på att tas bort från binutils och betraktas som\n föråldrad av utvecklarna.',
  'Compared ELF support, drop-in replacement and upstream deprecation.'),
 'firefox-esr-l10n-uk': (
  'Ukrainskt språkpaket för Firefox ESR',
  ' Firefox ESR är en kraftfull och utbyggbar webbläsare med stöd för modern\n webbprogramteknik.\n .\n Detta paket innehåller lokaliseringen av Firefox ESR till ukrainska.',
  'Compared browser capabilities and Ukrainian locale.'),
 'python3-png': (
  'Läsare och skrivare för PNG i ren Python (Python 3)',
  ' Modulen PyPNG ger stöd för PNG-bilder. Den läser och skriver PNG-filer med\n alla tillåtna bitdjup (1/2/4/8/16/24/32/48/64 bitar per pixel) och\n färgkombinationer. Dessa omfattar gråskala (1/2/4/8/16 bitar), RGB, RGBA och\n LA (gråskala med alfa) med 8/16 bitar per kanal samt palettbilder\n (1/2/4/8 bitar). Adam7-sammanflätning stöds vid både läsning och skrivning.\n Ett antal valfria block kan anges vid skrivning och tolkas vid läsning,\n däribland tRNS, bKGD och gAMA.\n .\n PyPNG är ingen högnivåverktygslåda för bildbehandling som PIL och har inte\n som mål att ersätta eller konkurrera med det. Styrkan ligger i det\n detaljerade och omfattande stödet för PNG-funktioner. Det kan också läsa och\n skriva Netpbm PAM-filer, främst som mellanformat för egna rutiner för\n PNG-bearbetning.\n .\n Detta paket innehåller Python 3-versionen.',
  'Compared PNG bit depths, color types, chunks, Adam7 and PAM support.'),
 'libqhull-dev': (
  'Beräkna konvexa höljen och relaterade strukturer (utvecklingsfiler)',
  ' Qhull beräknar konvexa höljen, Delaunay-trianguleringar, snitt av halvplan\n kring en punkt, Voronoi-diagram samt Delaunay-trianguleringar och\n Voronoi-diagram för de mest avlägsna punkterna. Det fungerar i två, tre,\n fyra och högre dimensioner.\n .\n Detta paket innehåller de filer som behövs för utveckling (headerfiler och\n bibliotek) samt bibliotekets dokumentation i HTML-format.',
  'Compared geometric structures, dimensionality and development files.'),
 'libjs-jquery-ui-touch-punch': (
  'Touch Punch för att lägga till beröringshändelser i jQuery UI',
  ' jQuery UI Touch Punch är en liten anpassning som gör det möjligt att\n använda beröringshändelser på webbplatser med gränssnittsbiblioteket jQuery\n UI. Touch Punch använder simulerade händelser för att koppla\n beröringshändelser till motsvarande mushändelser.',
  'Compared simulated events and touch-to-mouse mapping.'),
 'quickshell': (
  'Flexibel verktygslåda för skrivbordsskal baserad på QtQuick',
  ' Quickshell är en verktygslåda för att bygga statusfält, gränssnittselement,\n låsskärmar och andra skrivbordskomponenter med Qt6 och QtQuick. Den stöder\n både Wayland och X11, med integrationer för PipeWire, MPRIS, systembrickan,\n PAM, Bluetooth och kompositorspecifika funktioner för Hyprland och Sway/i3.\n Konfigurationen görs deklarativt i QML med omedelbar omladdning vid ändring.',
  'Compared supported compositors, integrations and live QML reload.'),
 'i3blocks': (
  'Mycket flexibel statusrad för fönsterhanteraren i3',
  ' Statusrad för fönsterhanteraren i3 och i3bar som hanterar klick, signaler\n och användarskript oberoende av programspråk.\n .\n Innehållet i varje block, till exempel tid, batteristatus och nätverksstatus,\n är utmatningen från ett kommando som användaren anger. Block uppdateras vid\n klick, med ett angivet tidsintervall eller vid en angiven signal, enligt\n användarens inställningar.\n .\n Målet är att följa i3bar-protokollet och erbjuda anpassning av bland annat\n textjustering, angelägenhetsgrad och färg.',
  'Compared block commands, update triggers and i3bar customization.'),
 'libarmadillo-dev': (
  'Kompakt C++-bibliotek för linjär algebra – headerfiler',
  ' Armadillo är ett smidigt C++-bibliotek för linjär algebra (matematik med\n matriser) som eftersträvar en god balans mellan hastighet och enkel\n användning. Det stöder heltal, flyttal och komplexa tal samt en delmängd av\n de trigonometriska och statistiska funktionerna. Det erbjuder också valfri\n integration med biblioteken LAPACK och ATLAS.\n .\n Detta paket innehåller Armadillos utvecklingsbibliotek och headerfiler.',
  'Compared matrix operations, supported numeric types and LAPACK/ATLAS.'),
}

def main():
    batch = ROOT/'DDTP-archive-yeager-reviewed-728.json'
    if batch.exists():
        raise ValueError('Batch already exists')
    records = [json.loads(l) for l in (ROOT/'DDTP-workbench-semantic-results.jsonl').read_text().splitlines()]
    writes = {json.loads(l)['package'] for l in (ROOT/'DDTP-archive-yeager-submissions.jsonl').read_text().splitlines()}
    rows = []
    for name,(short,long,note) in TEXT.items():
        prior = next(r for r in reversed(records) if r['package']==name)
        source = prior['item']
        if (name in writes or prior['status'] not in ('needs_check','correction_needs_check')
            or sha(source['original_short'],source['original_long'])!=prior['source_sha256']
            or candidate_sha(source)!=prior['candidate_sha256']):
            raise ValueError(name+': source or prior status changed')
        row = dict(source,candidate_short=short,candidate_long=long,
            review_stage='yeager_local',review_note=note,language_checked=True,
            second_pass_checked=False,advisory_only=True)
        row['candidate_long'] = '\n'.join(
            '\n'.join(textwrap.wrap(line.strip(), width=78, initial_indent=' ',
                subsequent_indent=' ', break_long_words=False, break_on_hyphens=False))
            if len(line)>80 else line for line in row['candidate_long'].splitlines())
        validate(row)
        if structure_issues(row['original_long'],row['candidate_long']) or issues(row):
            raise ValueError(name+': local checks failed')
        rows.append(row)
    with tempfile.TemporaryDirectory(prefix='ddtp-stage-728-') as tmp:
        stage = Path(tmp)/batch.name
        write_json(stage,rows)
        subprocess.run([sys.executable,str(ROOT/'ddtp_alla_granskningar.py'),str(stage)],check=True,cwd=ROOT)
        qa = json.loads(stage.with_name(stage.stem+'-alla-granskningar.json').read_text())
        if (qa['batch_sha256']!=hashlib.sha256(stage.read_bytes()).hexdigest()
            or qa['all_five_reports_current']!=len(rows) or qa['lint_errors']):
            raise ValueError('Five-tool QA failed')
        with (ROOT/'.ddtp-independent-evidence.lock').open('a') as lock:
            fcntl.flock(lock,fcntl.LOCK_EX)
            evidence = ROOT/'DDTP-separate-language-reviews.json'
            reviews = json.loads(evidence.read_text())
            existing = {r['package'] for r in reviews}
            collisions = existing.intersection(r['package'] for r in rows)
            if collisions:
                raise ValueError('Existing review evidence requires an explicit revision: '
                                 + ', '.join(sorted(collisions)))
            for row in rows:
                reviews.append(dict(package=row['package'],source_sha256=row['source_sha256'],
                    candidate_sha256=candidate_sha(row),batch=batch.name,
                    review_method='local_assistant_source_comparison',review_note=row['review_note']))
            write_json(evidence,reviews)
            for path in [p for p in Path(tmp).iterdir() if p!=stage]+[stage]:
                fd,temp = tempfile.mkstemp(dir=ROOT,prefix='.'+path.name+'.')
                os.close(fd)
                shutil.copyfile(path,temp)
                os.replace(temp,ROOT/path.name)
    print('Staged',len(rows),'source-compared corrections')

if __name__ == '__main__':
    main()
