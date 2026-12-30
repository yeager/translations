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
 'libcap2': (
  'POSIX 1003.1e-kapabiliteter (bibliotek)',
  ' Libcap implementerar användarrymdsgränssnitten till de kapabiliteter enligt\n POSIX 1003.1e som finns i Linuxkärnor. Dessa kapabiliteter delar upp\n den fullständiga root-behörigheten i separata privilegier.\n .\n Detta paket innehåller det delade biblioteket.',
  'Compared POSIX capabilities, user-space interfaces and shared library.'),
 'libzstd1': (
  'Snabb algoritm för förlustfri komprimering',
  ' Zstd, en förkortning av Zstandard, är en snabb algoritm för förlustfri\n komprimering, avsedd för komprimering i realtid med en komprimeringsgrad\n i nivå med zlib.\n .\n Detta paket innehåller det delade biblioteket.',
  'Compared real-time lossless compression and zlib compression ratio.'),
 'wireless-tools': (
  'Verktyg för att hantera Linux Wireless Extensions',
  ' Detta paket innehåller verktygen Wireless, som används för att hantera\n Linux Wireless Extensions. Wireless Extension är ett gränssnitt som gör det\n möjligt att ställa in WLAN-specifika parametrar och hämta specifik\n statistik.',
  'Compared the interface, WLAN parameters and statistics.'),
 'libpci-dev': (
  'PCI-verktyg – utvecklingsfiler',
  ' Detta paket innehåller headerfilerna <pci/pci.h>, <pci/config.h> och\n <pci/header.h> samt det statiska biblioteket libpci.\n .\n PCI-verktygen är en samling program för att undersöka och ändra\n konfigurationen hos PCI-enheter. Alla bygger på ett gemensamt portabelt\n bibliotek (libpci), som ger åtkomst till PCI-konfigurationsutrymmet på\n flera olika operativsystem.',
  'Compared exact header paths, static library and PCI configuration space.'),
 'libibverbs-dev': (
  'Utvecklingsfiler för biblioteket libibverbs',
  ' libibverbs är ett bibliotek som låter processer i användarrymden använda\n RDMA-”verbs” enligt InfiniBand Architecture Specification och RDMA\n Protocol Verbs Specification. iWARP-Ethernetkort stöder RDMA över\n hårdvaruavlastad TCP/IP, medan InfiniBand är en nätverksteknik med hög\n genomströmning och låg latens. InfiniBand-värdkanalsadaptrar (HCA) och\n iWARP-kort stöder ofta direkt hårdvaruåtkomst från användarrymden\n (förbikoppling av kärnan), och libibverbs stöder detta när det finns.\n .\n Paketet behövs för att kompilera program som länkar mot libibverbs1.\n Det innehåller de headerfiler och eventuella statiska bibliotek som behövs\n för kompileringen.',
  'Compared RDMA specifications, hardware offload and development files.'),
 'kompare': (
  'Visare av filskillnader',
  ' Kompare visar skillnader mellan filer. Det kan jämföra innehållet i\n filer eller kataloger samt skapa, visa och sammanfoga patchfiler.\n .\n Detta paket ingår i modulen KDE Software Development Kit.',
  'Compared file and directory comparison and patch operations.'),
}

def main():
    batch = ROOT/'DDTP-archive-yeager-reviewed-717.json'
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
    with tempfile.TemporaryDirectory(prefix='ddtp-stage-717-') as tmp:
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
