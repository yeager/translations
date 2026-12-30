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
 'yubikey-touch-detector': (
  'Verktyg som meddelar när din YubiKey väntar på beröring',
  ' Detta paket tillhandahåller ett verktyg som kan upptäcka när den anslutna\n YubiKey-enheten väntar på att du ska röra vid den. Det är utformat för att\n integreras med andra gränssnittskomponenter och visa en visuell indikator.\n .\n Som standard erbjuder verktyget ett dataflöde via en sockel till andra\n gränssnittsintegrationer och kan skicka aviseringar via libnotify till ett\n skrivbord som implementerar freedesktop.org:s specifikation för\n skrivbordsaviseringar. Andra integrationer kan finnas för att visa en\n beröringsindikator direkt i fönsterhanteraren.',
  'Compared touch detection, socket feed and desktop notifications.'),
 'python3-cmarkgfm': (
  'Python-bindningar för rendering av GitHub-anpassad Markdown',
  ' cmark-gfm är en utökad version av C-referensimplementationen av CommonMark,\n en genomarbetad version av Markdown-syntaxen med en specifikation.\n .\n Denna förgrening lägger till tillägg för GitHub Flavored Markdown i den\n ursprungliga implementationen, enligt specifikationen.\n .\n Detta paket tillhandahåller Python-bindningar till biblioteket cmark-gfm.',
  'Compared CommonMark, GFM extensions and Python bindings.'),
 'python3-gitdb': (
  'Git-objektdatabas i ren Python (Python 3)',
  ' Projektet GitDB implementerar gränssnitt för läs- och skrivåtkomst till\n Git-arkiv. I kärnan finns paketet db, som innehåller alla databastyper som\n behövs för att läsa ett helt Git-arkiv. Dessa är LooseObjectDB, PackedDB och\n ReferenceDB, som kombineras i GitDB för att täcka alla delar av\n Git-databasen.\n .\n Detta paket innehåller Python 3.x-modulen.',
  'Compared database class identifiers and read/write interfaces.'),
 'marble-data': (
  'Datafiler för Marble',
  ' Marble är en virtuell jordglob och världsatlas med kartverktyg som du kan\n använda för att lära dig mer om jorden och andra planeter. En minimal\n uppsättning geografiska data ingår, så att det kan användas utan\n internetanslutning.\n .\n Detta paket innehåller de arkitekturoberoende datafilerna för den virtuella\n jordgloben Marble.\n .\n Detta paket ingår i KDE:s utbildningsmodul.',
  'Compared virtual globe, offline data and architecture-independent files.'),
 'marble-qt-data': (
  'Datafiler för Marble (utan KDE-beroenden)',
  ' Marble är en virtuell jordglob och världsatlas med kartverktyg som du kan\n använda för att lära dig mer om jorden och andra planeter. En minimal\n uppsättning geografiska data ingår, så att det kan användas utan\n internetanslutning.\n .\n Detta paket innehåller de arkitekturoberoende datafilerna för Qt-versionen\n av den virtuella jordgloben Marble.\n .\n Detta paket ingår i KDE:s utbildningsmodul.',
  'Compared Qt-only data and preserved the KDE module statement.'),
 'pulseaudio-module-jack': (
  'jackd-moduler för ljudservern PulseAudio',
  ' PulseAudio, tidigare känt som Polypaudio, är en ljudserver för POSIX- och\n WIN32-system. Det ersätter ljudservern ESD direkt och har betydligt bättre\n latens, mixnings- och omsamplingskvalitet samt övergripande arkitektur.\n .\n Dessa moduler gör att PulseAudio kan ansluta till en jackd-demon.\n .\n Modulerna heter module-jack-sink och module-jack-source.',
  'Compared ESD replacement, JACK connection and exact module names.'),
 'gir1.2-lokdocview-0.1': (
  'Introspektionsdata för GTK+ 3-komponenten som omsluter LibreOffice',
  ' LOKDocView är en GTK+ 3-komponent som omsluter LibreOffice-funktionaliteten\n och tillhandahåller ett enkelt API för program som använder komponenten.\n .\n Detta paket innehåller introspektionsdata.',
  'Compared GTK widget wrapping, API and introspection data.'),
 'python3-aeidon': (
  'Läsa, skriva och bearbeta textbaserade undertextfiler',
  ' aeidon är fristående från paketet gaupol, som tillhandahåller ett\n undertextredigeringsprogram med ett grafiskt GTK+-gränssnitt.',
  'Compared the separation of aeidon and the Gaupol editor.'),
 'shadowsocks-libev': (
  'Lättviktig och säker SOCKS5-proxy',
  ' Shadowsocks-libev är en lättviktig och säker SOCKS5-proxy för inbyggda\n enheter och enklare datorer med begränsad kapacitet.\n .\n Shadowsocks-libev inspirerades av Shadowsocks i Python. Det har skrivits\n om i ren C och är endast beroende av libev, mbedTLS och några andra små\n bibliotek.',
  'Compared target devices, implementation language and dependencies.'),
 'kdevelop-data': (
  'Datafiler för utvecklingsmiljön KDevelop',
  ' KDevelop är en fri utvecklingsmiljö med öppen källkod (IDE). Den erbjuder\n redigering, navigering och felsökning för flera programspråk samt\n integration med flera byggsystem och versionshanteringssystem genom sin\n insticksmodulbaserade arkitektur.\n .\n Detta paket innehåller arkitekturoberoende data för KDevelop.',
  'Compared IDE capabilities, plugin architecture and data files.'),
}

def main():
    batch = ROOT/'DDTP-archive-yeager-reviewed-724.json'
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
    with tempfile.TemporaryDirectory(prefix='ddtp-stage-724-') as tmp:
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
