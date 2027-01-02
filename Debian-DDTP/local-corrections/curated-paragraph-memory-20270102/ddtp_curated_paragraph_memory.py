"""Reuse exact source paragraphs from assistant-curated drafts as suggestions."""
import collections
import hashlib
import json
import textwrap
from pathlib import Path

from ddtp_local_workbench import parts
from ddtp_queue_correct_worker import sha, candidate_sha
from ddtp_structure_gate import structure_issues

# These batches contain complete assistant source comparisons, not account votes.
BATCHES = ('3169c45fc0476c527113', 'ee393ddc7c5dddc77271', '28f9c24bdf16390b382c',
           '75031a28db267eab987c', '874232f4ab4515c9f5bb', '44d6897cb4fbb974d5bd')


def independently_reviewed_rows(root):
    """Yield only separately checked drafts with exact five-tool evidence."""
    from ddtp_agent_review_evidence import digest, verified_finding
    from ddtp_content_scope import requires_scope_review
    from ddtp_structure_gate import source_list_markers
    from ddtp_local_translate import RISK

    tools = {'svlang', 'hunspell-sv', 'swedish-tm', 'l10n-lint', 'swedish-foss-terminology'}
    for path in sorted(root.glob('malin-independent-*.json')):
        try:
            report = json.loads(path.read_text())
            batch_name, qa_name = report['batch'], report['qa_report']
            if (report.get('signed_source_verified') is not True
                    or Path(batch_name).name != batch_name or Path(qa_name).name != qa_name):
                continue
            batch, qa_path = root / batch_name, root / qa_name
            if digest(batch) != report['batch_sha256'] or digest(qa_path) != report['qa_sha256']:
                continue
            qa = json.loads(qa_path.read_text())
            if qa.get('batch_sha256') != report['batch_sha256']:
                continue
            rows = {r['package']: r for r in json.loads(batch.read_text())}
            checks = {r['package']: r for r in qa['rows']}
            report_hash = digest(path)
            for finding in report['rows']:
                name = finding['package']
                row, check = rows.get(name), checks.get(name)
                if not row or not check:
                    continue
                source, candidate = sha(row['original_short'], row['original_long']), candidate_sha(row)
                if (finding.get('verdict') != 'equivalent'
                        or not verified_finding(path.name, report_hash, row, source, candidate, root)
                        or row.get('source_sha256') != source
                        or check.get('source_sha256') != source or check.get('candidate_sha256') != candidate
                        or not check.get('all_five_reports_current') or check.get('lint_errors')
                        or check.get('lint_warnings')
                        or not all(check.get('tools_current', {}).get(t) is True for t in tools)
                        or requires_scope_review(row['original_short'], row['original_long'])
                        or RISK.search(row['original_short']+' '+row['original_long'])
                        or source_list_markers(row['original_long'])
                        or structure_issues(row['original_long'], row['candidate_long'])):
                    continue
                yield row, dict(batch=batch_name, review=path.name, review_sha256=report_hash,
                                package=name, source_sha256=source, candidate_sha256=candidate)
        except (OSError, ValueError, KeyError, TypeError):
            continue


def build(spool):
    from ddtp_local_comparison_tmx import rejected_agent_revisions
    rejected = rejected_agent_revisions(spool.parent)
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
            if (row['package'],check['source_sha256'],check['candidate_sha256']) in rejected:
                continue
            en,sv = parts(row['original_long']),parts(row['candidate_long'])
            if len(en) != len(sv) or structure_issues(row['original_long'],row['candidate_long']):
                continue
            for source,target in zip(en,sv):
                if len(source) >= 35 and target and source != target:
                    entries[source].setdefault(target, dict(batch=token,package=row['package'],
                        source_sha256=check['source_sha256'],candidate_sha256=check['candidate_sha256']))
    for row, proof in independently_reviewed_rows(spool.parent):
        if (row['package'],proof['source_sha256'],proof['candidate_sha256']) in rejected:
            continue
        en, sv = parts(row['original_long']), parts(row['candidate_long'])
        if len(en) != len(sv):
            continue
        for source, target in zip(en, sv):
            if len(source) >= 35 and target and source != target:
                entries[source].setdefault(target, proof)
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
