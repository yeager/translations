"""Reuse unambiguous exact English paragraphs from signed Debian Swedish text.

This supplies draft wording only. It never establishes review or approval.
"""
import collections
import hashlib
import json
import os
import re
import textwrap

from ddtp_build_debian_fallback import INDEX, descriptions
from ddtp_local_workbench import collapse, parts
from ddtp_structure_gate import source_list_markers, structure_issues

SEP = re.compile(r'\n[ \t]*\.[ \t]*\n')


def build(verify=True):
    if verify:
        from ddtp_build_debian_fallback import verify_indexes
        verify_indexes()
    release = hashlib.sha256((INDEX/'InRelease').read_bytes()).hexdigest()
    cache = INDEX/('sv-paragraph-memory-'+release+'.json')
    if cache.exists():
        return json.loads(cache.read_text())
    swedish = {}
    for md5, _, lines in descriptions(INDEX/'Translation-sv.bz2'):
        if lines[0].startswith('Description-sv: '):
            swedish.setdefault(md5, set()).add('\n'.join(lines[1:]))
    memory = collections.defaultdict(set)
    for filename in ('Translation-en.xz', 'Translation-contrib-en.xz'):
        for md5, _, lines in descriptions(INDEX/filename):
            if md5 not in swedish or not lines[0].startswith('Description-en: '):
                continue
            short, long = lines[0].split(': ', 1)[1], '\n'.join(lines[1:])
            if hashlib.md5((short+'\n'+long+'\n').encode()).hexdigest() != md5:
                continue
            if source_list_markers(long):
                continue
            en = parts(long)
            for target in swedish[md5]:
                sv = parts(target)
                if len(en) != len(sv) or structure_issues(long, target):
                    continue
                for a, b in zip(en, sv):
                    if len(a) >= 35 and b and a != b:
                        memory[a].add((b, md5))
    result = {}
    for source, values in memory.items():
        targets = {v[0] for v in values}
        if len(targets) == 1:
            result[source] = [next(iter(targets)), min(v[1] for v in values)]
    tmp = cache.with_suffix('.tmp')
    tmp.write_text(json.dumps(result, ensure_ascii=False))
    os.replace(tmp, cache)
    return result


def apply(item, memory):
    if item.get('local_comparison_report') or item.get('local_source_comparison_note'):
        return item
    from ddtp_structure_gate import source_list_markers
    if source_list_markers(item['candidate_long']):
        return item
    source = item['original_long']
    if source_list_markers(source):
        return item
    en, sv = parts(source), parts(item['candidate_long'])
    if len(en) != len(sv):
        return item
    refs = []
    for i, paragraph in enumerate(en):
        if paragraph in memory:
            replacement, md5 = memory[paragraph]
            if replacement != sv[i]:
                sv[i] = replacement
                refs.append(dict(paragraph=i, description_md5=md5))
    if not refs:
        return item
    long = '\n .\n'.join(textwrap.fill(p, 79, initial_indent=' ', subsequent_indent=' ',
                    break_long_words=False, break_on_hyphens=False) for p in sv)
    if structure_issues(source, long):
        return item
    return dict(item, candidate_long=long, signed_paragraph_references=refs,
                language_checked=False, second_pass_checked=False, advisory_only=True)


def migrate(db, memory, limit=50):
    """Queue changed drafts for the full QA and comparison process again."""
    from ddtp_advisory_triage import triage
    from ddtp_queue_correct_worker import candidate_sha
    from ddtp_offline_review import preferred_revision
    count = 0
    rows = db.execute("SELECT package,source,candidate,rank,release,item FROM jobs "
                      "WHERE status='model_pending' ORDER BY rank,package").fetchall()
    for package, source, old, rank, release, raw in rows:
        if preferred_revision(db,package,source,old):
            continue
        item = json.loads(raw)
        if (item.get('signed_paragraph_references') or item.get('local_source_comparison_note')
                or item.get('curated_paragraph_references')):
            continue
        revised = apply(item, memory)
        new = candidate_sha(revised)
        if new == old or triage(revised)['issues']:
            continue
        with db:
            if db.execute('SELECT 1 FROM jobs WHERE package=? AND source=? AND candidate=?',
                          (package, source, new)).fetchone():
                continue
            changed = db.execute("UPDATE jobs SET status='superseded' WHERE package=? "
                                 "AND source=? AND candidate=? AND status='model_pending'",
                                 (package, source, old)).rowcount
            if not changed:
                continue
            db.execute('INSERT INTO jobs(package,source,candidate,rank,release,item,status) '
                       "VALUES(?,?,?,?,?,?,'qa_pending')",
                       (package, source, new, rank, release, json.dumps(revised, ensure_ascii=False)))
            count += 1
        if count >= limit:
            break
    return count
