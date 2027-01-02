"""Reuse unambiguous exact signed synopses as unapproved draft wording."""
import collections
import hashlib
import json
import os
from ddtp_build_debian_fallback import INDEX, descriptions

def unique(values):
    result = {}
    for source, pairs in values.items():
        targets = {target for target, _ in pairs}
        if len(targets) == 1:
            result[source] = [next(iter(targets)), min(md5 for _, md5 in pairs)]
    return result

def build():
    release = hashlib.sha256((INDEX/'InRelease').read_bytes()).hexdigest()
    cache = INDEX/('sv-short-memory-'+release+'.json')
    if cache.exists():
        return json.loads(cache.read_text())
    sv = collections.defaultdict(set)
    for md5, _, lines in descriptions(INDEX/'Translation-sv.bz2'):
        if lines[0].startswith('Description-sv: '):
            sv[md5].add(lines[0].split(': ',1)[1])
    values = collections.defaultdict(set)
    for filename in ('Translation-en.xz', 'Translation-contrib-en.xz'):
        for md5, _, lines in descriptions(INDEX/filename):
            if md5 not in sv or not lines[0].startswith('Description-en: '):
                continue
            short = lines[0].split(': ',1)[1]
            long = '\n'.join(lines[1:])
            if hashlib.md5((short+'\n'+long+'\n').encode()).hexdigest() != md5:
                continue
            if len(short) < 12:
                continue
            for target in sv[md5]:
                if target and target != short:
                    values[short].add((target,md5))
    result = unique(values)
    tmp = cache.with_suffix('.tmp')
    tmp.write_text(json.dumps(result,ensure_ascii=False))
    os.replace(tmp,cache)
    return result

def apply(item, memory):
    if (item.get('signed_short_reference') or item.get('local_source_comparison_note')
            or item.get('local_comparison_report')):
        return item
    match = memory.get(item['original_short'])
    if not match or match[0] == item['candidate_short']:
        return item
    return dict(item,candidate_short=match[0],signed_short_reference=match[1],
                language_checked=False,second_pass_checked=False,advisory_only=True)

def migrate(db, memory, limit=50):
    from ddtp_queue_correct_worker import candidate_sha
    from ddtp_advisory_triage import triage
    from ddtp_offline_review import preferred_revision
    rows = db.execute("SELECT package,source,candidate,rank,release,item FROM jobs "
                      "WHERE status='model_pending' ORDER BY rank,package").fetchall()
    count = 0
    for name, source, old, rank, release, raw in rows:
        if preferred_revision(db,name,source,old):
            continue
        item = json.loads(raw)
        revised = apply(item,memory)
        new = candidate_sha(revised)
        if new == old or triage(revised)['issues']:
            continue
        with db:
            if db.execute('SELECT 1 FROM jobs WHERE package=? AND source=? AND candidate=?',
                          (name,source,new)).fetchone():
                continue
            changed = db.execute("UPDATE jobs SET status='superseded' WHERE package=? AND source=? "
                                 "AND candidate=? AND status='model_pending'",(name,source,old)).rowcount
            if not changed:
                continue
            db.execute("INSERT INTO jobs(package,source,candidate,rank,release,item,status) "
                       "VALUES(?,?,?,?,?,?,'qa_pending')",
                       (name,source,new,rank,release,json.dumps(revised,ensure_ascii=False)))
            count += 1
        if count >= limit:
            break
    return count
