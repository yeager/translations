#!/usr/bin/env python3
"""Replace unsent batch 475 drafts after direct source comparison."""
import fcntl
import json
import time
from contextlib import nullcontext
from ddtp_autonomous_intake import write_json
from ddtp_package_flags import flag
from ddtp_package_flags import blocked_revisions
from ddtp_queue_correct_worker import candidate_sha, sha
from ddtp_workbench_semantic_stage import ROOT, EVIDENCE, stage, append

FIXES = {
    'python3-wcmatch': (
        'Bibliotek för matchning av filnamn med jokertecken (Python 3)',
        ' Wildcard Match tillhandahåller utökade versioner av fnmatch, glob och\n pathlib för filmatchning och globbning som närmare följer Bash. Dessa\n bibliotek liknar Pythons inbyggda bibliotek genom att erbjuda liknande\n gränssnitt för att matcha, filtrera och globba filsystemet. De innehåller\n också funktioner från Bashs globbning, såsom maskering med omvänt snedstreck,\n klammerexpansion och utökade globbmönster. De lägger även till funktioner\n som globmatch, som fungerar som fnmatch men för sökvägar.\n .\n Wildcard Match lägger också till filsökningsverktyget wcmatch, byggt på\n fnmatch och globmatch. Det skrevs ursprungligen för Rummage men bröts ut\n till detta projekt för att kunna användas av andra projekt.\n .\n Bash används som vägledning för beteendet hos fnmatch och glob. Beteendet\n kan skilja sig mellan Bash-versioner, men målet är att följa de senaste\n relevanta ändringarna.\n .\n Detta paket installerar biblioteket för Python 3.',
        'Matchning, globbning, verktygsnamn och Bash-funktioner har jämförts med källan.'),
    'libjs-jquery-datatables-extensions': (
        'Tillägg till jQuery-tillägget för tabeller från olika datakällor',
        ' DataTables är ett tillägg till JavaScript-biblioteket jQuery. Det är ett\n flexibelt verktyg som bygger på stegvis förbättring och lägger till avancerade\n interaktionsfunktioner som sidindelning med varierande längd och filtrering\n i realtid för HTML-tabeller.\n .\n DataTables funktioner kan utökas med insticksprogrammen på denna sida,\n vilka ger fler alternativ för användarinteraktion och konfiguration.\n Detta paket innehåller dessa tillägg.',
        'Sidindelning, filtrering och insticksprogrammens funktion har kontrollerats.'),
    'r-cran-nleqslv': (
        'Lös system av icke-linjära ekvationer',
        ' Lös ett system av icke-linjära ekvationer med en Broyden- eller\n Newtonmetod och välj globala strategier som linjesökning och tillitsregion.\n Det går att använda en numeriskt beräknad eller användarangiven Jacobimatris,\n ange en bandad numerisk Jacobimatris och tillåta en singulär eller\n illa konditionerad Jacobimatris.',
        'Broyden, Newton, trust region och de olika Jacobimatriserna återges enligt källan.'),
    'r-cran-openxlsx': (
        'GNU R-paket för att läsa och skriva XLSX-filer',
        ' Paketet openxlsx förenklar skapandet av Excel-filer i XLSX-format genom\n ett högnivågränssnitt för att skriva, formatera och redigera kalkylblad.\n Med hjälp av Rcpp är läs- och skrivtiderna jämförbara med paketen xlsx\n och XLConnect, med fördelen att beroendet av Java försvinner.',
        'Paketnamn, filformat, arbetsblad och jämförelsen av läs- och skrivtider har kontrollerats.'),
    'r-cran-pbapply': (
        'Lägg till en förloppsindikator i funktioner av typen *apply',
        ' Ett lättviktspaket som lägger till en förloppsindikator i vektoriserade\n R-funktioner (*apply). Den kan enkelt läggas till i funktioner där det är\n användbart att visa förloppet, till exempel bootstrap. Typ och stil för\n indikatorn, med procenttal eller återstående tid, kan ställas in via\n alternativ. Flera bakändar för parallell bearbetning stöds, däribland\n mirai och future.',
        'Future är namnet på en bakände och har bevarats. Progress bar är en förloppsindikator.'),
    'r-cran-recipes': (
        'Förbehandling och egenskapsutvinning för modellering',
        ' Ett recept förbereder data för modellering. Vi tillhandahåller ett\n utbyggbart ramverk där steg för egenskapsutvinning kan kedjas ihop för\n att förbehandla data. Statistiska parametrar för stegen kan skattas från\n en första datamängd och sedan tillämpas på andra datamängder. Resultatet\n kan därefter användas som indata till statistiska modeller eller modeller\n för maskininlärning.',
        'Stegens kedjning, parameterskattning och användning på andra datamängder har kontrollerats.'),
    'r-cran-spatstat.geom': (
        'Geometriska funktioner i spatstat-familjen',
        ' Definierar rumsliga datatyper och stöder geometriska operationer på\n dem. Datatyperna omfattar punktmönster, fönster (domäner), pixelbilder,\n linjesegmentmönster, tessellationer och hyperramar. Funktionerna omfattar\n skapande och bearbetning av data via kommandoraden eller ett grafiskt\n gränssnitt, plottning, geometriska operationer (rotation, förskjutning,\n omskalning och affin transformation), konvexa höljen, diskretisering och\n pixelering, Dirichlet-tessellation, Delaunay-triangulering, parvisa avstånd,\n avstånd till närmaste granne, avståndstransformering, morfologiska operationer\n (erosion, dilation, slutning och öppning), kvadraträkning, geometrisk mätning,\n geometrisk kovarians, färgkartor, kalkyl på rumsliga domäner, Gaussisk\n oskärpa, nivåmängder och transekter av bilder, skärningar mellan objekt\n samt matchning med minsta avstånd. Rumsliga data på nätverk omfattas inte.\n De stöds av paketet spatstat.linnet.',
        'Samtliga uppräknade datatyper och geometriska operationer samt undantaget för nätverk har jämförts med källan.'),
    'libecore-wl2-1': (
        'Ecore-funktioner för Wayland-skärmar',
        ' Ecore är ett bibliotek med hjälpfunktioner. Det tillhandahåller\n abstraktioner för att hantera timers, markeringar, Xdnd, händelseloopar\n och mycket mer. Mycket av Ecores funktionalitet implementeras i externa\n moduler.\n .\n Detta paket innehåller Ecore-omslaget och hjälpfunktionerna för Wayland.',
        'Timers och selections avser timers och markeringar. Xdnd och Wayland har bevarats.'),
    'r-cran-tseries': (
        'GNU R-paket för tidsserieanalys och beräkningsfinans',
        ' Detta CRAN-paket ger ytterligare funktioner för tidsserieanalys samt\n flera rutiner för beräkningsfinans.',
        'Förkortningen comp. finance avser computational finance.'),
    'r-cran-usethis': (
        'Automatisera paket- och projektupplägg',
        ' Automatisera uppgifter för att sätta upp paket och projekt som annars\n utförs manuellt. Det omfattar att konfigurera enhetstester, testtäckning,\n kontinuerlig integration, Git, GitHub, licenser samt projekt för Rcpp och\n RStudio, med mera.',
        'Konfiguration av tester, verktyg och projekt har jämförts med källan.'),
    'wlr-randr': (
        'Verktyg för att hantera utgångar på en Wayland-kompositör',
        ' Ett kommandoradsgränssnitt för att ställa in storlek, skala och\n orientering för en skärmutgång. Det är Waylands motsvarighet till xrandr\n under X11. Verktyget kräver att kompositören implementerar protokollet\n wlr output management. För närvarande stöder bara wlroots-baserade\n kompositörer detta protokoll.',
        'Outputs avser skärmutgångar. Protokollnamn och stödet i wlroots har bevarats.'),
    'r-cran-rpostgresql': (
        'GNU R-paket med databasgränssnitt och drivrutin för PostgreSQL',
        ' Detta paket tillhandahåller en DBI-kompatibel drivrutin för R för\n åtkomst till PostgreSQL-databaser.',
        'DBI-överensstämmelse och åtkomst till PostgreSQL återges uttryckligen.'),
    'fonts-lohit-taml': (
        'Lohit TrueType-teckensnitt för tamil',
        ' Detta paket tillhandahåller Lohit TrueType-teckensnitt för tamil (ta),\n som främst används i den indiska delstaten Tamil Nadu.',
        'Språkets namn, språkkoden och delstaten har kontrollerats.'),
    'dbconfig-pgsql': (
        'PostgreSQL-stöd för dbconfig-common',
        ' Detta paket säkerställer stöd för PostgreSQL i ramverket dbconfig-common\n och bör finnas i beroendelistan för paket som kräver PostgreSQL-stöd\n från dbconfig-common.\n .\n Systemadministratörer som inte vill att dbconfig-common ska sköta\n databashanteringen bör i stället installera dbconfig-no-thanks.',
        'Beroendelistan och alternativpaketet återges enligt källan.'),
    'r-cran-shinyjs': (
        'Förbättra enkelt användarupplevelsen i Shiny-appar på några sekunder',
        ' Utför vanliga användbara JavaScript-åtgärder i Shiny-appar för att\n förbättra dem avsevärt utan att behöva kunna JavaScript. Exempel är att\n dölja ett element, inaktivera ett inmatningsfält, återställa det till sitt\n ursprungliga värde och fördröja kodkörning några sekunder. Det finns\n många fler funktioner för både användare och utvecklare. shinyjs kan\n också användas för att enkelt anropa egna JavaScript-funktioner från R.',
        'Exemplen och anrop från R har jämförts med källan.'),
    'deluge-console': (
        'BitTorrent-klient med flera gränssnitt (textgränssnitt)',
        ' Deluge är en BitTorrent-klient skriven i Python. Den använder en\n klient-servermodell med stöd för flera användargränssnitt som kan\n ansluta till deluged som körs utan grafiskt gränssnitt på en server.\n .\n Detta paket innehåller textgränssnittet (ncurses).',
        'Headless avser serverprocessen utan grafiskt gränssnitt. ncurses är bevarat.'),
    'python3-flufl.lock': (
        'NFS-säker filbaserad låsning med tidsgränser (Python 3)',
        ' Detta paket tillhandahåller en NFS-säker filbaserad låsalgoritm som\n har inspirerats av GNU/Linux-manualsidan open(2), närmare bestämt\n beskrivningen av alternativet O_EXCL.',
        'Influenced by betyder inspirerad av. open(2) och O_EXCL är bevarade.'),
    'r-cran-dt': (
        'GNU R-gränssnitt till JavaScript-biblioteket DataTables',
        ' Dataobjekt i R kan återges som HTML-tabeller med JavaScript-biblioteket\n DataTables, vanligtvis via R Markdown eller Shiny. Biblioteket DataTables\n ingår i detta R-paket. Paketnamnet DT är en förkortning av DataTables.',
        'Bibliotekets egennamn DataTables ska bevaras. Wrapper återges som gränssnitt.'),
    'r-cran-rcppprogress': (
        'Avbrytbar förloppsindikator för C++ i GNU R-paket',
        ' Detta GNU R-paket gör det möjligt att visa en förloppsindikator i\n R-konsolen för långvariga beräkningar i C++-kod och att avbryta dem\n även i flertrådad kod, vanligtvis med OpenMP.',
        'Förloppsindikatorn och avbrytning av flertrådade beräkningar har kontrollerats.'),
}

def main():
    with (ROOT / '.ddtp-workbench-stage.lock').open('a') as stage_lock:
        fcntl.flock(stage_lock, fcntl.LOCK_EX)
        # These exact old revisions were quarantined while holding the
        # submission lock. Do not contend with unrelated paced writes.
        with nullcontext():
            batch = ROOT / 'DDTP-archive-yeager-reviewed-475.json'
            old = {r['package']: r for r in json.loads(batch.read_text())}
            evidence = {r['package']: r for r in json.loads(EVIDENCE.read_text())}
            journal = ROOT / 'DDTP-archive-yeager-submissions.jsonl'
            receipts = {r['package']: r for r in map(json.loads, journal.read_text().splitlines())}
            path = ROOT / 'DDTP-archive-replacements.json'
            manifest = json.loads(path.read_text())
            jobs = []
            for name, (short, long, note) in FIXES.items():
                if name in manifest or evidence[name]['batch'] != batch.name:
                    continue
                if receipts.get(name, {}).get('status') in ('attempt_started', 'saved_verified'):
                    print(name, 'requires live correction', flush=True)
                    continue
                row = old[name]
                if (name, row['source_sha256'], candidate_sha(row)) not in blocked_revisions():
                    raise ValueError(name + ': old revision must be quarantined first')
                if sha(row['original_short'], row['original_long']) != row['source_sha256']:
                    raise ValueError(name + ': source mismatch')
                revised = dict(row, candidate_short=short, candidate_long=long)
                old_hash, new_hash = candidate_sha(row), candidate_sha(revised)
                if old_hash == new_hash or evidence[name]['candidate_sha256'] != old_hash:
                    raise ValueError(name + ': revision mismatch')
                flag(name, 'manual_hold', 'Incorrect Swedish superseded after source comparison.',
                     row['source_sha256'], old_hash)
                manifest[name] = dict(old_batch=batch.name, old_candidate_sha256=old_hash,
                    source_sha256=row['source_sha256'], new_candidate_sha256=new_hash, note=note)
                entry = dict(package=name, source_sha256=row['source_sha256'],
                    candidate_sha256=new_hash, item=revised, status='compared',
                    protocol='local-assistant-source-v1', manual_note=note,
                    compared_at=time.time(), timestamp=time.time(), origin=batch.name)
                jobs.append((revised, entry))
            if jobs:
                write_json(path, manifest)
        # Release the submission lock during the local QA tools. Old revisions
        # remain blocked, and replacements require completed evidence to submit.
        if jobs:
            stage(jobs)
            for _, entry in jobs:
                append(entry)
        print('Source-compared replacements prepared', len(jobs))

if __name__ == '__main__':
    main()
