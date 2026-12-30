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
TEXT = {'r-cran-listenv': ('Miljöer som beter sig (nästan) som listor', " Listmiljöer är miljöer med listegenskaper. Till exempel är elementen i en\n listmiljö ordnade och kan nås och itereras över med indexering, till exempel 'x <- listenv(a = 1,\n b = 2); for (i in seq_along(x)) x[[i]] <- x[[i]] ^ 2; y <- as.list(x)'.", 'Compared list-like environment behavior and preserved the R example.'), 'libcairo-gobject-perl': ('Integrering av Cairo i Glibs typsystem i Perl', ' Cairo::GObject registrerar Cairos typer (Cairo::Context, Cairo::Surface\n med flera) i Glibs typsystem så att de kan användas på vanligt sätt i\n signaler och egenskaper.', 'Compared type registration and exact Cairo class identifiers.'), 'r-cran-fnn': ('Snabba närmaste-granne-algoritmer och tillämpningar för GNU R', ' Här implementeras snabba algoritmer för k närmaste grannar med täckträd\n och kd-träd samt tillhörande tillämpningar, däribland KNN-klassificering,\n regression och informationsmått.', 'Compared nearest-neighbor tree algorithms and applications.'), 'firefox-esr-l10n-bg': ('Bulgariskt språkpaket för Firefox ESR', ' Firefox ESR är en kraftfull och utbyggbar webbläsare med stöd för modern\n webbprogramteknik.\n .\n Detta paket innehåller lokaliseringen av Firefox ESR till bulgariska.', 'Compared Firefox ESR and Bulgarian locale.'), 'r-cran-domc': ('Parallell bakände för %dopar% i GNU R med multicore', ' Detta paket tillhandahåller en parallell bakände för funktionen %dopar%\n med Simon Urbaneks multicore-paket.', 'Compared parallel backend and exact R identifiers.'), 'r-cran-furrr': ('Tillämpa mappningsfunktioner parallellt med futures', ' Implementationer av familjen map()-funktioner från purrr som kan köras\n med valfri bakände som future stöder, till exempel parallellt på den lokala\n datorn eller distribuerat på ett beräkningskluster.', 'Compared purrr mappings and future-supported execution.'), 'grace': ('Verktyg för att rita och plotta XY-diagram', ' Grace är ett klickverktyg som låter användaren rita X-Y-diagram. Det är\n programmet som tidigare var känt som Xmgr.\n .\n Några av funktionerna är användardefinierad skalning, skalstreck,\n etiketter, symboler, linjestilar, färger, polynomregression, splines,\n löpande medelvärden, DFT/FFT, kors- och autokorrelation, batchläge för\n obevakad plottning och stöd för utskrift till PostScript, FrameMaker och\n flera bildformat.', 'Compared plotting features, transforms and output formats.'), 'r-cran-decor': ('Hämta koddekorationer i GNU R', " Hämtar dekoreringar i kodkommentarer för C++-språk på formen '\\\\ [[xyz]]', which are used for automated\n wrapping of C++ functions.", 'Compared comment decorations and preserved the literal annotation.'), 'r-cran-sftime': ('Klasser och metoder för enkla geoobjekt med en tidskolumn', ' Klasser och metoder för rumsliga objekt med en registrerad tidskolumn,\n särskilt för oregelbundna rumstidsdata. Tidskolumnen kan ha valfri typ men\n måste vara ordinal. Regelbundet ordnade rumstidsdata (vektor- eller\n rasterdatakuber) hanteras av paketet stars.', 'Compared ordinal time columns and stars data cubes.')}

def main():
    batch = ROOT/'DDTP-archive-yeager-reviewed-726.json'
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
    with tempfile.TemporaryDirectory(prefix='ddtp-stage-726-') as tmp:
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
