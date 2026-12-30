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
from pathlib import Path
from ddtp_autonomous_intake import write_json
from ddtp_queue_correct_worker import candidate_sha, sha
from ddtp_send_parallel import validate
from ddtp_structure_gate import structure_issues
from ddtp_surface_language import issues

ROOT = Path(__file__).resolve().parent
TEXT = {
 'libsqlite3-0': (
  'Delat SQLite 3-bibliotek',
  ' SQLite är ett C-bibliotek som implementerar en SQL-databasmotor. Program\n som länkar till SQLite-biblioteket kan komma åt SQL-databaser utan att köra\n en separat RDBMS-process.',
  'Compared the SQL engine, library linking and absence of a separate RDBMS process.'),
 'liblzma5': (
  'Kompressionsbibliotek för XZ-formatet',
  ' XZ är efterföljaren till kompressionsformatet Lempel-Ziv/Markov-chain\n Algorithm, som kräver mycket minne vid komprimering men ger kraftfull\n komprimering, ofta bättre än bzip2, samt snabb och enkel dekomprimering.\n .\n Liblzmas ursprungliga format är XZ. Det stöder även råa strömmar utan\n huvud och det äldre LZMA-formatet som används av lzma. För 7-Zips\n besläktade format används paketet p7zip i stället.',
  'Checked XZ, LZMA, raw streams and the p7zip reference against the source.'),
 'gvfs': (
  'Virtuellt filsystem för användarrymden – GIO-modul',
  ' gvfs är ett virtuellt filsystem för användarrymden där monterade filsystem\n körs som separata processer som kommunicerar via D-Bus. Det innehåller\n också en GIO-modul som ger alla program som använder GIO-API:t stöd för\n gvfs. Det går även att göra gvfs-monteringarna tillgängliga för program\n som inte använder GIO via FUSE.\n .\n Paketet innehåller GIO-modulen som låter program använda gvfs-monteringarna.',
  'Compared D-Bus communication, GIO integration and FUSE access with the source.'),
 'libxt6t64': (
  'X11-biblioteket X Toolkit Intrinsics',
  ' libXt tillhandahåller X Toolkit Intrinsics, ett abstrakt widgetbibliotek\n som andra verktygslådor bygger på. Xt ligger till grund för många\n verktygslådor, däribland Athena-widgets (Xaw) och LessTif, en\n Motif-implementation.\n .\n Mer information om X.Org finns på <URL:http://www.X.org>\n .\n Modulen finns på git://anongit.freedesktop.org/git/xorg/lib/libXt',
  'Checked the Xt, Xaw and LessTif relationships and preserved the source URLs.'),
}

def main():
    batch = ROOT/'DDTP-archive-yeager-reviewed-711.json'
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
        validate(row)
        if structure_issues(row['original_long'],long) or issues(row):
            raise ValueError(name+': local checks failed')
        rows.append(row)
    with tempfile.TemporaryDirectory(prefix='ddtp-stage-711-') as tmp:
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
