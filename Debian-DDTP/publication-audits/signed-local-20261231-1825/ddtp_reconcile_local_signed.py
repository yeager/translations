#!/usr/bin/env python3
"""Reconcile local drafts with exact signed Forky English and Swedish text."""
import json
import hashlib
import time
from collections import Counter, defaultdict
from pathlib import Path
from ddtp_build_debian_fallback import INDEX, descriptions, verify_indexes
from ddtp_offline_review import ROOT, SPOOL, connect
from ddtp_verify_signed_publications import text_key
from ddtp_queue_correct_worker import sha, candidate_sha

def main():
    verify_indexes()
    db = connect()
    states = ('assistant_compared', 'local_compared', 'model_pending', 'needs_check')
    rows = db.execute("SELECT package,source,candidate,item,status,evidence FROM jobs "
                      "WHERE status IN (?,?,?,?)", states).fetchall()
    wanted = {(p,s) for p,s,_,_,_,_ in rows}
    ids = defaultdict(set)
    for path in (INDEX/'Translation-en.xz', INDEX/'Translation-contrib-en.xz'):
        for md5, package, lines in descriptions(path):
            if not lines or not lines[0].startswith('Description-en: '):
                continue
            short, long = lines[0].split(': ',1)[1], '\n'.join(lines[1:])
            if hashlib.md5((short+'\n'+long+'\n').encode()).hexdigest() != md5:
                continue
            key = (package, sha(short,long))
            if key in wanted:
                ids[key].add(md5)
    relevant = {m for values in ids.values() for m in values}
    sv = defaultdict(set)
    for md5, _, lines in descriptions(INDEX/'Translation-sv.bz2'):
        if md5 in relevant and lines and lines[0].startswith('Description-sv: '):
            sv[md5].add(text_key(lines[0].split(': ',1)[1], '\n'.join(lines[1:])))
    results = []
    release = hashlib.sha256((INDEX/'InRelease').read_bytes()).hexdigest()
    for package, source, candidate, raw, status, evidence in rows:
        item = json.loads(raw)
        if (sha(item['original_short'],item['original_long']) != source
                or candidate_sha(item) != candidate):
            continue
        target = text_key(item['candidate_short'],item['candidate_long'])
        matches = sorted(m for m in ids[(package,source)] if target in sv[m])
        if not matches:
            continue
        results.append(dict(package=package,source_sha256=source,candidate_sha256=candidate,
                            previous_status=status,description_md5=matches))
        note = json.loads(evidence) if evidence else {}
        note['signed_publication'] = dict(release_sha256=release,checked_at=time.time(),
                                          description_md5=matches,scope='Forky signed index')
        with db:
            db.execute("UPDATE jobs SET status='already_published',evidence=?,retry=0 "
                       "WHERE package=? AND source=? AND candidate=? AND status=?",
                       (json.dumps(note,ensure_ascii=False),package,source,candidate,status))
    report = dict(checked_at=time.time(),release_sha256=release,rows=results)
    path = SPOOL/'signed-local-reconciliation.json'
    temp = path.with_suffix('.tmp')
    temp.write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
    temp.replace(path)
    print('Exact signed local matches:',len(results),dict(Counter(r['previous_status'] for r in results)))
    db.close()

if __name__ == '__main__':
    main()
