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
 'fonts-sil-gentiumplus-compact': (
  'Utökad smart typsnittsfamilj för latin, grekiska och kyrilliska',
  ' Gentium (”som tillhör folken” på latin) är en Unicode-baserad\n typsnittsfamilj som utformats för att de många folk som använder latinsk\n skrift ska kunna skapa lättlästa publikationer av hög kvalitet. Formen är\n avsedd att vara mycket lättläst, relativt kompakt och visuellt tilltalande.\n Gentium har vunnit ett ”Certificate of Excellence in Typeface Design” i\n två stora internationella typsnittstävlingar, bukva:raz! (2001) och TDC2003\n (2003). Målet är att tillhandahålla en enda Unicode-baserad typsnittsfamilj\n med ett omfattande urval av glyfer för nästan alla skrivsystem baserade på\n latinsk eller kyrillisk skrift, oavsett om de används fonetiskt eller\n ortografiskt, och ett matchande grekiskt typsnitt. Det finns också stöd för\n andra tecken och symboler som är användbara för språkforskare. Typsnittet\n använder modern typsnittsteknik för att hantera komplexa typografiska\n frågor, som att placera godtyckliga kombinationer av grundglyfer och\n diakritiska tecken optimalt.\n .\n Gentium Plus bygger på den ursprungliga formen av Gentium. Det har nu\n samma fullständiga stöd för OpenType och Graphite som Doulos SIL och Charis\n SIL, inklusive fullständigt IPA-stöd.\n .\n Gentium Plus Compact är en särskild variant där måtten för radavstånd har\n ändrats till ”Tight” med TypeTuner. Fler typsnittskällor, inklusive\n webbtypsnitt och motsvarande exempel, finns i huvudutgåvan av Gentium Plus.\n .\n Arbete pågår med feta och feta kursiva varianter samt en komplett familj\n med bokvikter.\n .\n Versioner för webben och exempel i HTML/CSS finns också.\n .\n De fullständiga typsnittskällorna finns offentligt på\n https://github.com/silnrsi/font-gentium\n Ett öppet arbetsflöde används för att bygga, testa och publicera utgåvor.',
  'Compared scripts, typographic technologies, font variants and source URL.'),
 'ardour': (
  'Digital ljudarbetsstation',
  ' Ardour är en flerkanalig hårddiskinspelare (HDR) och digital\n ljudarbetsstation (DAW). Det kan användas för att styra, spela in, redigera\n och köra komplexa ljuduppsättningar.\n .\n Ardour stöder professionella ljudgränssnitt genom ALSA-projektet, som\n tillhandahåller väl utformade enhetsdrivrutiner och API:er av hög kvalitet\n för ljudin- och utmatning under Linux. Alla gränssnitt som ALSA stöder kan\n användas med Ardour. Hit hör den helt digitala RME Hammerfall med 26 kanaler,\n Midiman Delta 1010 och många andra.\n .\n Ardour stöder 24-bitars sampel och använder flyttal internt. Det har\n icke-linjär redigering med obegränsad ångring, en konfigurerbar mixer, stöd\n för MTC i master- och slavläge samt kompatibilitet med MIDI-styrytor.\n .\n Det stöder MIDI Machine Control och kan därför styras från alla\n MMC-styrenheter och många moderna digitala mixrar.\n .\n Ardour innehåller en kraftfull ljudredigerare och arrangör för flera spår\n som är helt oförstörande och klarar alla vanliga icke-linjära\n redigeringsåtgärder, som att infoga, ersätta, radera, flytta, trimma, välja,\n klippa, kopiera och klistra in. Redigeraren har obegränsad ångra- och\n gör om-funktion och kan spara oberoende ”versioner” av ett spår eller ett\n helt verk.\n .\n Ardours redigerare stöder den gemenskapsutvecklade insticksstandarden\n LADSPA. Godtyckliga kedjor av insticksmoduler kan kopplas till valfri del av\n ett spår. Varje mixerkanal kan ha valfritt antal ingångar och utgångar, även\n utöver mono, stereo och 5.1. En panorering för valfritt antal kanaler ingår\n med stöd för olika panoreringsmodeller. Det finns sändningar före och efter\n volymreglaget, var och en med egna nivå- och panoreringsreglage. Varje mixerkanal\n fungerar som en egen buss, så antalet bussar i Ardour är obegränsat. Valfritt\n antal kanaler kan mixas samman till en annan kanal.\n .\n Ardours kanalkapacitet begränsas endast av antalet kanaler i\n ljudgränssnittet och disksystemets förmåga att strömma data fram och tillbaka.\n .\n JACK (JACK Audio Connection Kit) används för all ljudin- och utmatning och\n gör det möjligt att utbyta data med andra program eller ljudgränssnitt i\n exakt samplingssynkronisering.\n .\n Ardour är oberoende av samplingsfrekvens och sampelstorlek. Maskinvaruformat\n från 8 till 32 bitar och frekvenser från 8 till 192 kHz stöds. Intern\n bearbetning sker i IEEE-flyttalsformat med 32 eller 64 bitar.\n .\n Mer information finns på <https://ardour.org/>.',
  'Compared audio formats, editing, routing, synchronization and URL.'),
 'needrestart-session': (
  'Kontroll av processer som behöver startas om i användarsessioner',
  ' needrestart kontrollerar vilka processer som behöver startas om efter\n biblioteksuppgraderingar. needrestart-session meddelar användarsessioner om\n deras inaktuella processer efter systemuppgraderingar.',
  'Compared library upgrades and notification of user sessions.'),
 'librime1t64': (
  'Rime Input Method Engine – kärnbibliotek',
  ' RIME är en förkortning av Rime Input Method Engine.\n .\n RIME är en lättviktig och utbyggbar motor för inmatningsmetoder som stöder\n olika scheman, däribland teckenbaserade metoder, romaniseringsbaserade\n metoder och metoder för kinesiska dialekter. Den kan sätta samman fraser och\n meningar intelligent och ge mycket noggrann utmatning av traditionell\n kinesiska. RIME:s plattformsoberoende kärnbibliotek är skrivet i C++ och kan\n fungera konsekvent på olika plattformar med operativsystemspecifika skal.\n .\n Detta paket innehåller kärnbiblioteket för RIME.',
  'Compared input schemes, traditional Chinese output and platform wrappers.'),
}

def main():
    batch = ROOT/'DDTP-archive-yeager-reviewed-719.json'
    if batch.exists():
        raise ValueError('Batch already exists')
    records = [json.loads(l) for l in (ROOT/'DDTP-workbench-semantic-results.jsonl').read_text().splitlines()]
    writes = {json.loads(l)['package'] for l in (ROOT/'DDTP-archive-yeager-submissions.jsonl').read_text().splitlines()}
    rows = []
    for name,(short,long,note) in TEXT.items():
        prior = next(r for r in reversed(records) if r['package']==name)
        source = prior['item']
        if (name in writes or prior['status']!='needs_check'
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
    with tempfile.TemporaryDirectory(prefix='ddtp-stage-719-') as tmp:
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
            for row in rows:
                reviews = [r for r in reviews if r['package']!=row['package']]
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
