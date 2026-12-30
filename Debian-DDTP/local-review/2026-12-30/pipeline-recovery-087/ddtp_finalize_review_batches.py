#!/usr/bin/env python3
"""Archive completed source-reviewed batches after exact read-back checks."""
import argparse,fcntl,hashlib,json,subprocess,sys
from pathlib import Path
from ddtp_queue_correct_worker import candidate_sha

ROOT=Path(__file__).resolve().parent
REPO=Path.home()/'.local/share/ddtp-translations-archive'

def records(path):
    if not path.exists(): return []
    lines=path.read_text().splitlines(keepends=True)
    return [json.loads(line) for line in lines if line.endswith('\n') and line.strip()]

def initialize_empty_public_check(path, receipts):
    """A superseded-only batch has no public text to verify."""
    if not receipts and not path.exists():
        path.write_text('')

def disposition(rows, history, evidence, root=ROOT):
    receipts=[]
    superseded=[]
    for row in rows:
        name=row['package']
        receipt=next((x for x in reversed(history) if x['package']==name
                      and x.get('source_sha256')==row['source_sha256']
                      and x.get('candidate_sha256')==candidate_sha(row)
                      and x['status']=='saved_verified'),None)
        if receipt:
            receipts.append(receipt);continue
        proof=evidence.get(name,{})
        other=proof.get('batch','')
        if (proof.get('source_sha256')==row['source_sha256']
            and proof.get('candidate_sha256')!=candidate_sha(row)
            and other.startswith('DDTP-archive-yeager-reviewed-')
            and Path(other).name==other and (root/other).is_file()):
            replacement=next((r for r in json.loads((root/other).read_text())
                              if r['package']==name),None)
            if (replacement and replacement.get('source_sha256')==row['source_sha256']
                and candidate_sha(replacement)==proof['candidate_sha256']):
                superseded.append(dict(package=name,source_sha256=row['source_sha256'],
                    candidate_sha256=candidate_sha(row),replacement_batch=other,
                    replacement_candidate_sha256=proof['candidate_sha256']))
                continue
        return None
    return receipts,superseded

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--dry-run',action='store_true')
    args=parser.parse_args()
    with (ROOT/'.ddtp-batch-finalizer.lock').open('a') as lock:
        try:fcntl.flock(lock,fcntl.LOCK_EX|fcntl.LOCK_NB)
        except BlockingIOError:return
        history=records(ROOT/'DDTP-archive-yeager-submissions.jsonl')
        evidence={r['package']:r for r in json.loads((ROOT/'DDTP-separate-language-reviews.json').read_text())}
        archived={p.name for p in (REPO/'Debian-DDTP').rglob(
            'DDTP-archive-yeager-reviewed-*.json')}
        for batch in sorted(ROOT.glob('DDTP-archive-yeager-reviewed-*.json')):
            suffix=batch.stem.rsplit('-',1)[-1]
            if not suffix.isdigit() or int(suffix)<523 or batch.name in archived:continue
            if list((REPO/'Debian-DDTP').glob(f'*/*batch-{suffix}')):continue
            stage=ROOT/f'ddtp_stage_source_review_{suffix}.py'
            qa_path=batch.with_name(batch.stem+'-alla-granskningar.json')
            if not qa_path.exists():continue
            qa=json.loads(qa_path.read_text());rows=json.loads(batch.read_text())
            if (not rows or qa.get('batch_sha256')!=hashlib.sha256(batch.read_bytes()).hexdigest()
                or qa.get('all_five_reports_current')!=len(rows) or qa.get('lint_errors')):
                continue
            result=disposition(rows,history,evidence)
            if result is None:continue
            receipts,superseded=result
            proofs=[]
            for row in rows:
                proof=evidence.get(row['package'],{})
                if (proof.get('batch')==batch.name
                    and proof.get('source_sha256')==row['source_sha256']
                    and proof.get('candidate_sha256')==candidate_sha(row)
                    and proof.get('review_method') in (
                        'local_assistant_source_comparison',
                        'local_model_separate_source_comparisons')):
                    proofs.append(proof)
                elif not any(x['package']==row['package'] for x in superseded):
                    break
            else:
                pass
            if len(proofs)+len(superseded)!=len(rows):continue
            if not stage.exists() and not all(
                p['review_method']=='local_model_separate_source_comparisons' for p in proofs):
                continue
            if args.dry_run:
                print(suffix,'ready',len(receipts),'saved',len(superseded),'superseded',flush=True)
                continue
            prefix=ROOT/f'DDTP-batch-{suffix}'
            Path(str(prefix)+'-review-evidence.json').write_text(
                json.dumps(proofs,ensure_ascii=False,indent=2)+'\n')
            receipt_path=Path(str(prefix)+'-save-receipts.json')
            public_path=Path(str(prefix)+'-public-verification.jsonl')
            receipt_path.write_text(json.dumps(receipts,ensure_ascii=False,indent=2)+'\n')
            # Fully superseded batches have no saved revisions to check.
            initialize_empty_public_check(public_path, receipts)
            if superseded:
                Path(str(prefix)+'-disposition.json').write_text(json.dumps(
                    {'superseded':superseded},ensure_ascii=False,indent=2)+'\n')
            # Reuse an existing complete check for the same exact candidates.
            expected={(r['package'],r['source_sha256'],r['candidate_sha256']) for r in receipts}
            checked={(r.get('package'),r.get('source_sha256'),r.get('candidate_sha256'))
                     for r in records(public_path)}
            if not expected.issubset(checked):
                if public_path.exists():public_path.unlink()
                subprocess.run([sys.executable,str(ROOT/'ddtp_verify_public.py'),str(batch),
                    '--output',str(public_path),'--submitted-only','--interval','10'],
                    cwd=ROOT,check=True)
            checked={(r.get('package'),r.get('source_sha256'),r.get('candidate_sha256'))
                     for r in records(public_path)}
            if not expected.issubset(checked):
                print(suffix,'public check incomplete',flush=True);continue
            subprocess.run([str(ROOT/'ddtp_archive_review_batch.sh'),suffix],cwd=ROOT,check=True)
            print(suffix,'archived',flush=True)

if __name__=='__main__':main()
