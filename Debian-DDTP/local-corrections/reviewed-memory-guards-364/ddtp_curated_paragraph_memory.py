"""Reuse exact source paragraphs from assistant-curated drafts as suggestions."""
import collections
import hashlib
import json
import textwrap

from ddtp_local_workbench import parts
from ddtp_queue_correct_worker import sha, candidate_sha
from ddtp_structure_gate import structure_issues

# These batches contain complete assistant source comparisons, not account votes.
BATCHES = ('3169c45fc0476c527113', 'ee393ddc7c5dddc77271', '28f9c24bdf16390b382c',
           '75031a28db267eab987c', '874232f4ab4515c9f5bb', '44d6897cb4fbb974d5bd')


def build(spool):
    entries = collections.defaultdict(dict)
    for token in BATCHES:
        batch = spool / ('batch-'+token+'.json')
        report = json.loads(batch.with_name(batch.stem+'-alla-granskningar.json').read_text())
        if report['batch_sha256'] != hashlib.sha256(batch.read_bytes()).hexdigest():
            raise ValueError('Stale curated batch '+token)
        checks = {r['package']:r for r in report['rows']}
        for row in json.loads(batch.read_text()):
            check = checks[row['package']]
            if not (check['source_sha256'] == sha(row['original_short'],row['original_long'])
                    and check['candidate_sha256'] == candidate_sha(row)
                    and check['all_five_reports_current'] and not check['lint_errors']):
                raise ValueError('Invalid curated QA '+row['package'])
            en,sv = parts(row['original_long']),parts(row['candidate_long'])
            if len(en) != len(sv) or structure_issues(row['original_long'],row['candidate_long']):
                continue
            for source,target in zip(en,sv):
                if len(source) >= 35 and target and source != target:
                    entries[source].setdefault(target, dict(batch=token,package=row['package'],
                        source_sha256=check['source_sha256'],candidate_sha256=check['candidate_sha256']))
    return {source:next(iter(targets.items())) for source,targets in entries.items() if len(targets)==1}


def apply(item, memory):
    if item.get('local_comparison_report') or item.get('local_source_comparison_note'):
        return item
    from ddtp_structure_gate import source_list_markers
    if source_list_markers(item['candidate_long']):
        return item
    source = item['original_long']
    en,sv = parts(source),parts(item['candidate_long'])
    if len(en) != len(sv) or structure_issues(source,item['candidate_long']):
        return item
    refs = []
    for i,paragraph in enumerate(en):
        if paragraph in memory:
            target,proof = memory[paragraph]
            if target != sv[i]:
                sv[i] = target
                refs.append(dict(paragraph=i,**proof))
    if not refs:
        return item
    long = '\n .\n'.join(textwrap.fill(p,79,initial_indent=' ',subsequent_indent=' ',
                    break_long_words=False,break_on_hyphens=False) for p in sv)
    if structure_issues(source,long):
        return item
    revised = dict(item,candidate_long=long,curated_paragraph_references=refs,
                   language_checked=False,second_pass_checked=False,advisory_only=True)
    if 'signed_paragraph_references' in revised:
        replaced = {ref['paragraph'] for ref in refs}
        revised['signed_paragraph_references'] = [
            ref for ref in revised['signed_paragraph_references'] if ref['paragraph'] not in replaced]
    return revised


def migrate(db, memory, limit=50):
    """Queue changed drafts for the normal QA and comparison gates."""
    from ddtp_advisory_triage import triage
    from ddtp_offline_review import preferred_revision
    count = 0
    rows = db.execute("SELECT package,source,candidate,rank,release,item FROM jobs "
                      "WHERE status='model_pending' ORDER BY rank,package").fetchall()
    for package,source,old,rank,release,raw in rows:
        item = json.loads(raw)
        if (sha(item['original_short'],item['original_long']) != source or candidate_sha(item) != old
                or item.get('curated_paragraph_references') or item.get('local_source_comparison_note')
                or preferred_revision(db,package,source,old)):
            continue
        revised = apply(item,memory)
        new = candidate_sha(revised)
        if new == old or triage(revised)['issues']:
            continue
        with db:
            if db.execute('SELECT 1 FROM jobs WHERE package=? AND source=? AND candidate=?',
                          (package,source,new)).fetchone():
                continue
            changed = db.execute("UPDATE jobs SET status='superseded' WHERE package=? AND source=? "
                                 "AND candidate=? AND status='model_pending'",(package,source,old)).rowcount
            if not changed:
                continue
            db.execute("INSERT INTO jobs(package,source,candidate,rank,release,item,status) "
                       "VALUES(?,?,?,?,?,?,'qa_pending')",
                       (package,source,new,rank,release,json.dumps(revised,ensure_ascii=False)))
            count += 1
        if count >= limit:
            break
    return count
