#!/usr/bin/env python3
"""Advisory svlang and hunspell-sv report for locally reviewed DDTP batches."""
import argparse
from concurrent.futures import ProcessPoolExecutor
import datetime
import hashlib
import json
import os
import re
import subprocess
import uuid
from pathlib import Path

ROOT=Path(__file__).parent
DICT=ROOT/'hunspell-sv-kallkod'/ 'sv_SE'

def sha(text):return hashlib.sha256(text.encode('utf-8')).hexdigest()

def identity(entry):
    return (entry['package'],entry.get('source_sha256'),
            sha(entry['candidate_short']+'\n'+entry['candidate_long']))

def failure(entry, exc):
    return {'package':entry['package'], 'description_id':entry.get('description_id'),
            'source_sha256':entry.get('source_sha256'), 'candidate_sha256':identity(entry)[2],
            'tool_error':type(exc).__name__, 'svlang':{}, 'hunspell_unknown':[],
            'advisory_only':True, 'autoapproved':False}

def result(entry, unknown, sv_report):
    return {'package':entry['package'], 'description_id':entry.get('description_id'),
        'source_sha256':entry.get('source_sha256'), 'candidate_sha256':identity(entry)[2],
        'checked_at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),
        'svlang':{'naturalness_score':sv_report.get('naturalness_score'),
                  'rare_words':sv_report.get('rare_words',[]),
                  'naturalness_issues':sv_report.get('naturalness_issues',[]),
                  'anglicisms':sv_report.get('anglicisms',[]),
                  'writing_issues':sv_report.get('writing_issues',[]),
                  'statistics':sv_report.get('statistics',{})},
        'hunspell_unknown':unknown, 'advisory_only':True, 'autoapproved':False}

def hunspell(text):
    hu=subprocess.run(['hunspell','-p','/dev/null','-d',str(DICT),'-l'],
                      input=text,text=True,capture_output=True,timeout=30)
    if hu.returncode!=0:raise RuntimeError('hunspell: '+hu.stderr[:300])
    return sorted(set(word.strip() for word in hu.stdout.splitlines() if word.strip()))

def check_with_unknown(task):
    entry, unknown=task
    text=entry['candidate_short']+'\n'+entry['candidate_long']
    try:
        from ddtp_svlang_batch import report
        return result(entry,unknown,report(text))
    except (subprocess.TimeoutExpired,RuntimeError,ValueError) as exc:
        return failure(entry,exc)

def check(entry):
    text=entry['candidate_short']+'\n'+entry['candidate_long']
    try:
        return check_with_unknown((entry,hunspell(text)))
    except (subprocess.TimeoutExpired,RuntimeError,ValueError) as exc:
        return failure(entry,exc)

def hunspell_batch(entries):
    """Use one dictionary load per chunk, preserving individual -l outputs."""
    texts=[e['candidate_short']+'\n'+e['candidate_long'] for e in entries]
    marker='zzzz'+uuid.uuid4().hex.translate(str.maketrans('0123456789abcdef','abcdefghijklmnop'))
    if any(marker in text for text in texts):raise ValueError('marker collision')
    payload=('\n'+marker+'\n').join(texts)+'\n'+marker+'\n'
    hu=subprocess.run(['hunspell','-p','/dev/null','-d',str(DICT),'-l'],
                      input=payload,text=True,capture_output=True,timeout=120)
    if hu.returncode!=0:raise RuntimeError('hunspell: '+hu.stderr[:300])
    groups,current=[],[]
    for line in hu.stdout.splitlines():
        word=line.strip()
        if word==marker:
            groups.append(sorted(set(current)))
            current=[]
        elif word:current.append(word)
    if current or len(groups)!=len(entries):
        raise RuntimeError('hunspell boundaries could not be verified')
    return groups

def parallel_results(entries, workers, chunk_size):
    with ProcessPoolExecutor(max_workers=workers) as pool:
        for offset in range(0,len(entries),chunk_size):
            chunk=entries[offset:offset+chunk_size]
            try:
                unknown=hunspell_batch(chunk)
            except (subprocess.TimeoutExpired,RuntimeError,ValueError):
                yield from (check(entry) for entry in chunk)
                continue
            yield from pool.map(check_with_unknown,zip(chunk,unknown),chunksize=4)

def usable(row):
    return (row and not row.get('tool_error') and isinstance(row.get('svlang'),dict)
            and isinstance(row.get('hunspell_unknown'),list))

def resource_mtime():
    """Reject cross-batch results older than the installed language tools."""
    paths=[ROOT/'ddtp_svlang_batch.py',DICT.with_suffix('.dic'),DICT.with_suffix('.aff'),
           Path('/usr/bin/hunspell'),Path('/usr/bin/svlang')]
    for root in (Path('/usr/lib/python3/dist-packages/svlang'),
                 Path('/usr/share/hunspell')):
        if root.exists():
            paths.extend(p for p in root.rglob('*') if p.is_file()
                         and (root.name=='svlang' and p.suffix in ('.py','.txt','.tsv')
                              or root.name=='hunspell' and p.name in ('sv_SE.dic','sv_SE.aff')))
    return max((p.stat().st_mtime for p in paths if p.exists()),default=0)

def sibling_cache(batch, wanted, cached):
    """Reuse exact advisory revisions across regenerated workbench snapshots."""
    if not re.fullmatch(r'DDTP-advisory-.+-[0-9a-f]{12}',batch.stem):
        return
    prefix=batch.stem.rsplit('-',1)[0]+'-'
    paths=sorted((p for p in batch.parent.glob(prefix+'*.sprakcheck.jsonl')
                  if p!=batch.with_name(batch.stem+'.sprakcheck.jsonl')),
                 key=lambda p:p.stat().st_mtime,reverse=True)[:4]
    earliest=resource_mtime()
    remaining=set(wanted)-set(cached)
    for path in paths:
        if not remaining:break
        if path.stat().st_mtime<earliest:continue
        with path.open(encoding='utf-8') as stream:
            for line in stream:
                try:
                    row=json.loads(line)
                    key=(row['package'],row.get('source_sha256'),row.get('candidate_sha256'))
                    if key not in remaining or not usable(row):continue
                    checked=datetime.datetime.fromisoformat(row['checked_at_utc']).timestamp()
                    if checked<earliest:continue
                    cached[key]=row
                    remaining.remove(key)
                except (ValueError,KeyError,TypeError):
                    continue


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--resume',action='store_true',help='Reuse complete, hash-matched rows')
    parser.add_argument('--workers',type=int,default=3,choices=(1,2,3,4))
    parser.add_argument('batches',nargs='+',type=Path)
    args=parser.parse_args()
    if not DICT.with_suffix('.dic').exists() or not DICT.with_suffix('.aff').exists():
        parser.error('hunspell-sv dictionary not found')
    for batch in args.batches:
        entries=json.loads(batch.read_text(encoding='utf-8'))
        report=batch.with_name(batch.stem+'.sprakcheck.jsonl')
        counts={'entries':0,'svlang_anglicisms':0,'svlang_writing_issues':0,'hunspell_unknown':0}
        cached={}
        if args.resume and report.exists():
            with report.open(encoding='utf-8') as stream:
                for line in stream:
                    try:
                        row=json.loads(line)
                        cached[(row['package'],row.get('source_sha256'),row.get('candidate_sha256'))]=row
                    except (ValueError,KeyError):continue
        eligible=[e for e in entries if (e.get('language_checked') or e.get('advisory_only'))
                  and e.get('candidate_long')]
        keys=[identity(e) for e in eligible]
        if len(set(keys))!=len(keys):raise ValueError('Duplicate entry identity')
        if args.resume and len(keys)>=500:
            sibling_cache(batch,keys,cached)
        # Preserve all reusable checkpoints before replacing the old report.
        temporary=report.with_name(report.name+'.'+str(os.getpid())+'.tmp')
        with temporary.open('w',encoding='utf-8') as output:
            for key in keys:
                if usable(cached.get(key)):
                    output.write(json.dumps(cached[key],ensure_ascii=False)+'\n')
        os.replace(temporary,report)
        pending=[e for e in eligible if not usable(cached.get(identity(e)))]
        results=(parallel_results(pending,args.workers,96)
                 if len(eligible)>=500 and args.workers>1 else (check(e) for e in pending))
        def count(row):
            counts['entries']+=1
            counts['svlang_anglicisms']+=len(row['svlang'].get('anglicisms',[]))
            counts['svlang_writing_issues']+=len(row['svlang'].get('writing_issues',[]))
            counts['hunspell_unknown']+=len(row['hunspell_unknown'])
        for key in keys:
            if usable(cached.get(key)):count(cached[key])
        with report.open('a',encoding='utf-8') as output:
            for row in results:
                output.write(json.dumps(row,ensure_ascii=False)+'\n')
                output.flush()
                count(row)
        print(report.name,counts)

if __name__=='__main__':main()
