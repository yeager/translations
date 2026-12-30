#!/usr/bin/env python3
"""Audit distinct current English descriptions against signed and local evidence."""
import csv,hashlib,json,re
from pathlib import Path
from ddtp_build_debian_fallback import ROOT,INDEX,verify_indexes,descriptions
from ddtp_queue_correct_worker import sha,candidate_sha
from ddtp_send_parallel import source_form_matches
from ddtp_model_account_review import segments
from ddtp_content_scope import requires_scope_review
from ddtp_local_translate import RISK

def source_matches(row,source):
    return (row.get('source_sha256')==sha(row.get('original_short',''),row.get('original_long',''))
        and source_form_matches(row['original_short'],source[0])
        and source_form_matches(row['original_long'],source[1]))

def complete_pass(values,count):
    return (isinstance(values,list) and len(values)==count
        and [v.get('index') for v in values]==list(range(count))
        and all(v.get('verdict')=='equivalent' for v in values))

def main():
    verify_indexes()
    with (ROOT/'.ddtp-current-popcon.tsv').open() as f:
        ranked=sorted(csv.DictReader(f,delimiter='\t'),key=lambda r:int(r['popcon_rank']))
    names={}
    for r in ranked:
        names.setdefault(r['beskrivnings_md5'],(r['paket'],int(r['popcon_rank'])))
    sources={}
    for path in (INDEX/'Translation-en.xz',INDEX/'Translation-contrib-en.xz'):
        for md5,_,lines in descriptions(path):
            if md5 not in names or not lines or not lines[0].startswith('Description-en: '):continue
            short=lines[0].split(': ',1)[1];long='\n'.join(lines[1:])
            if hashlib.md5((short+'\n'+long+'\n').encode()).hexdigest()==md5:
                sources[md5]=(short,long)
    sv={m for m,_,_ in descriptions(INDEX/'Translation-sv.bz2')} & names.keys()
    stages={k:set() for k in ('draft','live_workbench','two_model_comparisons','staged','owner_saved')}
    for pattern in ('DDTP-popcon-batch-*-utkast.json','DDTP-debian-fallback-*-utkast.json'):
        for path in ROOT.glob(pattern):
            for r in json.loads(path.read_text()):
                m=r.get('description_md5')
                if m in sources:stages['draft'].add(m)
    for path in ROOT.glob('DDTP-review-workbench-*.json'):
        for r in json.loads(path.read_text()):
            m=r.get('description_md5')
            if m in sources and r.get('live_source_checked') and source_matches(r,sources[m]):
                stages['live_workbench'].add(m)
    log=ROOT/'DDTP-workbench-semantic-results.jsonl'
    with log.open() as f:
        for line in f:
            try:r=json.loads(line)
            except json.JSONDecodeError:continue
            x=r.get('item') or {};m=x.get('description_md5')
            if (r.get('status')!='compared' or m not in sources
                or not source_matches(x,sources[m]) or candidate_sha(x)!=r.get('candidate_sha256')
                or x['source_sha256']!=r.get('source_sha256')):continue
            try:count=len(segments(x))
            except (KeyError,ValueError):continue
            if complete_pass(r.get('first'),count) and complete_pass(r.get('second'),count):
                stages['two_model_comparisons'].add(m)
    from ddtp_batch_paths import archive_batches
    saved=set()
    with (ROOT/'DDTP-archive-yeager-submissions.jsonl').open() as f:
        for line in f:
            try:r=json.loads(line)
            except json.JSONDecodeError:continue
            if r.get('status')=='saved_verified':
                saved.add((r.get('package'),r.get('source_sha256'),r.get('candidate_sha256')))
    for path in archive_batches(ROOT):
        for r in json.loads(path.read_text()):
            m=r.get('description_md5')
            if m not in sources or not source_matches(r,sources[m]):continue
            stages['staged'].add(m)
            if (r['package'],r['source_sha256'],candidate_sha(r)) in saved:
                stages['owner_saved'].add(m)
    missing=set(names)-sv
    actionable=[]
    for m in sorted(missing-stages['live_workbench'],key=lambda m:names[m][1]):
        if m not in sources:continue
        short,long=sources[m]
        if requires_scope_review(short,long) or RISK.search(short+' '+long):continue
        name,rank=names[m]
        actionable.append(dict(package=name,popcon_rank=rank,description_md5=m))
        if len(actionable)==50:break
    result=dict(scope='Signed Forky main and contrib English descriptions represented in the current Popcon list',
        release_sha256=hashlib.sha256((INDEX/'InRelease').read_bytes()).hexdigest(),
        unique_descriptions=len(names),package_rows=len(ranked),signed_english_verified=len(sources),
        signed_swedish_present=len(sv),signed_swedish_absent=len(missing),
        local_evidence_for_missing={k:len(v & missing) for k,v in stages.items()},
        note='Local stage counts overlap. Staging and owner saves do not prove separate reviews or signed publication.',
        next_without_live_workbench=actionable)
    dest=ROOT/'DDTP-coverage-audit.json'
    from ddtp_autonomous_intake import write_json
    write_json(dest,result)
    print('Signed Swedish',len(sv),'/',len(names),'live workbench',len(stages['live_workbench'] & missing),
          'owner saved',len(stages['owner_saved'] & missing))
if __name__=='__main__':main()
