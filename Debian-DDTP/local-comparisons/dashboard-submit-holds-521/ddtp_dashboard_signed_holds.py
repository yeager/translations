"""Reconcile stale dashboard review jobs against a verified signed archive."""
import hashlib
from functools import lru_cache


def digest(short, long):
    return hashlib.sha256((short+'\n'+long).encode()).hexdigest()


@lru_cache(maxsize=1)
def _signed_pairs(release_hash):
    from ddtp_build_debian_fallback import INDEX, descriptions, verify_indexes
    verify_indexes()
    translations={}
    for md5,_,lines in descriptions(INDEX/'Translation-sv.bz2'):
        if lines and lines[0].startswith('Description-sv: '):
            translations[md5]=digest(lines[0].split(': ',1)[1], '\n'.join(lines[1:]))
    result={}
    for md5,name,lines in descriptions(INDEX/'Translation-en.xz'):
        if md5 not in translations or not lines or not lines[0].startswith('Description-en: '):
            continue
        short=lines[0].split(': ',1)[1]
        long='\n'.join(lines[1:])
        if hashlib.md5((short+'\n'+long+'\n').encode()).hexdigest()!=md5:
            continue
        result[(name,digest(short,long.lstrip(" ")))]=translations[md5]
    return result


def hold_signed_alternates(db, now):
    """Hold stale differing revisions for reconciliation; never claim approval."""
    import json
    from ddtp_build_debian_fallback import INDEX
    release=hashlib.sha256((INDEX/'InRelease').read_bytes()).hexdigest()
    signed=_signed_pairs(release)
    updates=[]
    for row in db.execute("SELECT id,package,payload FROM jobs WHERE (stage LIKE 'review_%' OR stage='submit') AND state='queued' AND source GLOB 'DDTP-batch-*-ready.json'"):
        item=json.loads(row['payload'])
        source=item.get('source_sha256')
        if not source or not item.get('candidate_short') or not item.get('candidate_long'):
            continue
        published=signed.get((row['package'],source))
        candidate=digest(item['candidate_short'],item['candidate_long'])
        if published:
            status=('signed_exact_review_unproven' if published==candidate
                    else 'signed_alternate_requires_reconciliation')
            result=dict(status=status,
                        signed_candidate_sha256=published,queued_candidate_sha256=candidate,
                        release_sha256=release)
            updates.append((json.dumps(result),now,row['id']))
    db.executemany("UPDATE jobs SET state='needs_check',result=?,updated_at=? WHERE id=? AND state='queued'",updates)
    return len(updates)
