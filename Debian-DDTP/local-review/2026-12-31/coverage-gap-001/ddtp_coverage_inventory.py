#!/usr/bin/env python3
"""Inventory unique signed English descriptions and local preparation by MD5."""
import csv
import hashlib
import json
from collections import Counter
from pathlib import Path
from ddtp_build_debian_fallback import ROOT, INDEX, descriptions, verify_indexes

PATTERNS = (
    'DDTP-popcon-batch-*-utkast.json', 'DDTP-debian-fallback-*-utkast.json',
    'DDTP-archive-yeager-reviewed-*.json', 'DDTP-ubuntu-proposals-*.json',
)

def inventory(english, swedish, prepared, ranks):
    """Count unique descriptions, retaining the best-ranked representative."""
    reps = {}
    for md5, package in english:
        rank = ranks.get((package, md5), 2**31)
        if md5 not in reps or (rank, package) < reps[md5]:
            reps[md5] = (rank, package)
    missing = set(reps) - set(swedish)
    covered = missing & set(prepared)
    rows = [dict(description_md5=m, package=reps[m][1],
                 popcon_rank=None if reps[m][0] == 2**31 else reps[m][0])
            for m in sorted(missing-covered, key=lambda m: (reps[m], m))]
    return dict(english_unique=len(reps), swedish_exact_description=len(set(reps)&set(swedish)),
                missing_swedish=len(missing), missing_with_local_preparation=len(covered),
                missing_without_local_preparation=len(rows)), rows

def main():
    verify_indexes()
    en = [(m,p) for file in ('Translation-en.xz','Translation-contrib-en.xz')
          for m,p,_ in descriptions(INDEX/file)]
    sv = {m for m,_,_ in descriptions(INDEX/'Translation-sv.bz2')}
    with (ROOT/'.ddtp-current-popcon.tsv').open() as f:
        ranks = {(r['paket'],r['beskrivnings_md5']):int(r['popcon_rank'])
                 for r in csv.DictReader(f,delimiter='\t')}
    prepared = set()
    candidates = set()
    staged = set()
    for path in {p for pattern in PATTERNS for p in ROOT.glob(pattern)}:
        try:
            rows = json.loads(path.read_text())
        except (ValueError,OSError):
            continue
        if not isinstance(rows,list): continue
        for row in rows:
            if not isinstance(row,dict): continue
            md5 = row.get('description_md5')
            if not md5 and isinstance(row.get('original_short'),str) and isinstance(row.get('original_long'),str):
                md5 = hashlib.md5((row['original_short']+'\n'+row['original_long']+'\n').encode()).hexdigest()
            if md5:
                prepared.add(md5)
                if row.get('candidate_short') or row.get('ubuntu_candidate_short'):
                    candidates.add(md5)
                if path.name.startswith('DDTP-archive-yeager-reviewed-'):
                    staged.add(md5)
    # Local translation references are tied to the specific fallback batch.
    for path in ROOT.glob('DDTP-debian-fallback-*-local-reference.jsonl'):
        batch = path.name.split('-')[3]
        draft = ROOT / f'DDTP-debian-fallback-{batch}-utkast.json'
        if not draft.exists(): continue
        by_name = {r['package']:r.get('description_md5') for r in json.loads(draft.read_text())}
        with path.open() as f:
            for line in f:
                try: row=json.loads(line)
                except ValueError: continue
                md5=by_name.get(row.get('package'))
                if md5 and row.get('status')=='draft' and row.get('candidate_short'):
                    candidates.add(md5)
    # Gap generation is advisory. Accept only references bound to its exact source.
    gap = ROOT/'DDTP-untranslated-gap-001.json'
    refs = ROOT/'DDTP-untranslated-gap-001-reference.jsonl'
    if gap.exists() and refs.exists():
        from ddtp_local_translate import digest, REVISION
        by_key = {(r['package'],digest([r['original_short'],*r['original_paragraphs']])):
                  r['description_md5'] for r in json.loads(gap.read_text())}
        with refs.open() as f:
            for line in f:
                try: row=json.loads(line)
                except ValueError: continue
                md5=by_key.get((row.get('package'),row.get('input_sha256')))
                if md5 and row.get('model_revision')==REVISION and row.get('status')=='draft' and row.get('candidate_short'):
                    candidates.add(md5)
    summary, rows = inventory(en,sv,prepared,ranks)
    missing = {m for m,_ in en} - sv
    summary.update(missing_with_swedish_candidate=len(missing & candidates),
                   missing_without_swedish_candidate=len(missing-candidates),
                   missing_in_staged_batches=len(missing & staged))
    missing_candidates = missing - candidates
    candidate_rows = []
    rank_by_md5 = {}
    for (name,md5), rank in ranks.items():
        rank_by_md5[md5] = min(rank_by_md5.get(md5,2**31),rank)
    names_by_md5 = {}
    for m,name in en: names_by_md5.setdefault(m,[]).append(name)
    for md5 in missing_candidates:
        names = names_by_md5[md5]
        name = min(names,key=lambda n:(ranks.get((n,md5),2**31),n))
        candidate_rows.append(dict(description_md5=md5,package=name,
            popcon_rank=rank_by_md5.get(md5)))
    candidate_rows.sort(key=lambda r:(r['popcon_rank'] or 2**31,r['package']))
    summary['scope'] = 'Signed Forky main and contrib English vs main Swedish; preparation is not approval'
    summary['release_sha256'] = hashlib.sha256((INDEX/'InRelease').read_bytes()).hexdigest()
    from ddtp_autonomous_intake import write_json
    write_json(ROOT/'DDTP-coverage-inventory.json',dict(summary=summary,unprepared=rows,without_swedish_candidate=candidate_rows))
    print(json.dumps(summary,ensure_ascii=False))

if __name__ == '__main__': main()
