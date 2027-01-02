#!/usr/bin/env python3
"""Export source-bound local comparison findings, explicitly labeled as drafts."""
import hashlib
import json
import re
import xml.etree.ElementTree as ET
from pathlib import Path
from ddtp_build_debian_fallback import INDEX, descriptions, verify_indexes
from ddtp_queue_correct_worker import sha, candidate_sha
from ddtp_content_scope import requires_scope_review
from ddtp_local_translate import RISK
from ddtp_structure_gate import structure_issues
from ddtp_advisory_triage import triage
from ddtp_semantic_hold import semantic_hold
from ddtp_agent_review_evidence import verified_finding

TOOLS={'svlang','hunspell-sv','swedish-tm','l10n-lint','swedish-foss-terminology'}

def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def rejected_agent_revisions(root):
    """Exclude revisions flagged by a separate semantic review."""
    rejected = set()
    for path in sorted(root.glob('malin-independent-*.json')):
        try:
            report = json.loads(path.read_text())
            batch_name = report['batch']
            if Path(batch_name).name != batch_name:
                continue
            batch = root / batch_name
            if digest(batch) != report['batch_sha256']:
                continue
            items = {r['package']: r for r in json.loads(batch.read_text())}
            report_hash = digest(path)
            for finding in report['rows']:
                if finding.get('verdict') not in ('incorrect', 'uncertain'):
                    continue
                name = finding['package']
                item = items.get(name)
                source, candidate = finding['source_sha256'], finding['candidate_sha256']
                if item and verified_finding(path.name, report_hash, item, source, candidate, root):
                    rejected.add((name, source, candidate))
        except (OSError, ValueError, TypeError, KeyError):
            continue
    return rejected


def model_review_rows(root, *, current=False):
    """Read exact model findings without treating them as account approvals.

    Negative findings remain useful for exclusion after a linter update.
    Positive exports additionally require the current five-tool report.
    """
    from ddtp_legacy_model_review import validate_row, validate_report, MODEL
    root = Path(root)
    for path in sorted(root.glob('model-local-legacy-*.json')):
        try:
            report = json.loads(path.read_text())
            name = report['batch']
            if (Path(name).name != name or report.get('reviewer_kind') != 'local_model'
                or report.get('model') != MODEL
                or report.get('independent_account_review') is not False):
                continue
            batch = root / name
            qa = batch.with_name(batch.stem + '-alla-granskningar.json')
            if (digest(batch) != report['batch_sha256']
                or digest(qa) != report['qa_sha256']):
                continue
            if current:
                findings = validate_report(batch, qa, path)
            else:
                findings = {f['package']: f for f in report['rows']}
            rows = json.loads(batch.read_text())
            if len(findings) != len(rows):
                continue
            # Validate the entire report before yielding any of it.
            checked = [(row, validate_row(row, findings[row['package']])) for row in rows]
            for row, finding in checked:
                yield row, finding, path.name
        except (OSError, ValueError, TypeError, KeyError, IndexError):
            continue


def exclude_rejected_agent_units(output, root):
    """Prevent other exports from reintroducing separately flagged pairs."""
    rejected = rejected_agent_revisions(root)
    pairs = set()
    for row, finding, _ in model_review_rows(root):
        if finding['verdict'] in ('incorrect', 'uncertain'):
            for field in ('short', 'long'):
                pairs.add((row['original_'+field], row['candidate_'+field]))
    if not rejected and not pairs:
        return 0
    for path in root.glob('malin-independent-*.json'):
        try:
            report = json.loads(path.read_text())
            batch_name = report['batch']
            if Path(batch_name).name != batch_name:
                continue
            batch = root / batch_name
            if digest(batch) != report['batch_sha256']:
                continue
            for row in json.loads(batch.read_text()):
                key = (row['package'], sha(row['original_short'], row['original_long']),
                       candidate_sha(row))
                if key in rejected:
                    for field in ('short', 'long'):
                        pairs.add((row['original_'+field], row['candidate_'+field]))
        except (OSError, ValueError, TypeError, KeyError):
            continue
    tree = ET.parse(output)
    body = tree.getroot().find('body')
    removed = 0
    for unit in list(body):
        if unit.tag != 'tu':
            continue
        variants = {v.get('{http://www.w3.org/XML/1998/namespace}lang'): v.findtext('seg')
                    for v in unit.findall('tuv')}
        if (variants.get('en'), variants.get('sv')) in pairs:
            body.remove(unit)
            removed += 1
    if removed:
        ET.indent(tree, space='  ')
        tree.write(output, encoding='utf-8', xml_declaration=True)
    return removed


def comparisons(root):
    """Read only complete, hash-bound comparison reports and current QA."""
    rejected = rejected_agent_revisions(root)
    rejected.update((r['package'], sha(r['original_short'], r['original_long']), candidate_sha(r))
                    for r, f, _ in model_review_rows(root)
                    if f['verdict'] in ('incorrect', 'uncertain'))
    model_checks = {}
    for row, finding, report in model_review_rows(root, current=True):
        source = sha(row['original_short'], row['original_long'])
        candidate = candidate_sha(row)
        if (finding['verdict'] != 'equivalent'
            or (row['package'], source, candidate) in rejected
            or requires_scope_review(row['original_short'], row['original_long'])
            or RISK.search(row['original_short']+' '+row['original_long'])
            or structure_issues(row['original_long'], row['candidate_long'])
            or triage(row)['issues'] or semantic_hold(row)):
            continue
        if report not in model_checks:
            path = Path(root) / report
            batch_name = json.loads(path.read_text())['batch']
            checks = json.loads((Path(root) / (Path(batch_name).stem+'-alla-granskningar.json')).read_text())
            model_checks[report] = {q['package']: q for q in checks['rows']}
        check = model_checks[report].get(row['package'], {})
        if (check.get('source_sha256') != source or check.get('candidate_sha256') != candidate
            or not check.get('all_five_reports_current') or check.get('lint_errors')
            or check.get('lint_warnings')
            or not all(check.get('tools_current', {}).get(t) is True for t in TOOLS)):
            continue
        yield row, report
    for path in sorted(root.glob('DDTP-*-comparison.json')):
        try:
            report=json.loads(path.read_text())
            if not isinstance(report,dict):
                continue
            if report.get('signed_source_verified') is True:
                batch_name=report['batch']
                findings=report['rows']
                qa_hash=report['qa_sha256']
            elif (report.get('comparison')=='passed' and report.get('reviewer')
                  and report.get('five_tool_reports_current')
                  and not report.get('lint_errors') and not report.get('lint_warnings')):
                batch_name=path.name.replace('-comparison.json','.json')
                findings=[dict(report,finding='semantically_equivalent')]
                qa_hash=report['qa_report_sha256']
            else:
                continue
            if Path(batch_name).name!=batch_name or not batch_name.endswith('.json'):
                continue
            batch=root/batch_name
            qa=batch.with_name(batch.stem+'-alla-granskningar.json')
            if digest(batch)!=report['batch_sha256'] or digest(qa)!=qa_hash:
                continue
            checks=json.loads(qa.read_text())
            if checks.get('batch_sha256')!=digest(batch):
                continue
            checks={q['package']:q for q in checks['rows']}
            rows={r['package']:r for r in json.loads(batch.read_text())}
            for f in findings:
                r=rows.get(f.get('package')); q=checks.get(f.get('package'))
                if not r or not q or f.get('finding')!='semantically_equivalent':
                    continue
                source=sha(r['original_short'],r['original_long'])
                candidate=candidate_sha(r)
                if ((r['package'],source,candidate) in rejected
                    or f.get('source_sha256')!=source or f.get('candidate_sha256')!=candidate
                    or q.get('source_sha256')!=source or q.get('candidate_sha256')!=candidate
                    or not q.get('all_five_reports_current') or q.get('lint_errors')
                    or q.get('lint_warnings') or not all(q.get('tools_current',{}).get(t) is True for t in TOOLS)
                    or requires_scope_review(r['original_short'],r['original_long'])
                    or RISK.search(r['original_short']+' '+r['original_long'])
                    or structure_issues(r['original_long'],r['candidate_long'])
                    or triage(r)['issues'] or semantic_hold(r)):
                    continue
                yield r,path.name
        except (OSError,ValueError,TypeError,KeyError):
            continue

def export(root,output):
    verify_indexes()
    candidates=list(comparisons(Path(root)))
    wanted={(r['package'],r.get('description_md5')) for r,_ in candidates}
    signed={}
    for filename in ('Translation-en.xz','Translation-contrib-en.xz'):
        for md5,name,lines in descriptions(INDEX/filename):
            if (name,md5) in wanted and lines and lines[0].startswith('Description-en: '):
                signed[(name,md5)]=(lines[0].split(': ',1)[1],'\n'.join(lines[1:]))
    units={}
    for r,report in candidates:
        if signed.get((r['package'],r.get('description_md5')))!=(r['original_short'],r['original_long']):
            continue
        for field in ('short','long'):
            pair=r['original_'+field],r['candidate_'+field]
            if all(x.strip() for x in pair):
                units.setdefault(pair,set()).add((r['package'],report))
    if not units:raise ValueError('No verified local comparison units')
    doc=ET.Element('tmx',version='1.4')
    ET.SubElement(doc,'header',creationtool='ddtp_local_comparison_tmx',creationtoolversion='1',
                  segtype='block',adminlang='en',srclang='en',datatype='PlainText')
    body=ET.SubElement(doc,'body')
    for (en,sv),refs in sorted(units.items()):
        tu=ET.SubElement(body,'tu',tuid=hashlib.sha256((en+'\n'+sv).encode()).hexdigest())
        ET.SubElement(tu,'prop',type='x-ddtp-package').text=', '.join(sorted({n for n,_ in refs}))
        ET.SubElement(tu,'prop',type='x-review-status').text='Local semantic comparison; approval and publication not asserted'
        ET.SubElement(tu,'prop',type='x-review-evidence').text=', '.join(sorted({p for _,p in refs}))
        for lang,text in [('en',en),('sv',sv)]:
            ET.SubElement(ET.SubElement(tu,'tuv',{'{http://www.w3.org/XML/1998/namespace}lang':lang}),'seg').text=text
    ET.indent(doc,space='  ')
    ET.ElementTree(doc).write(output,encoding='utf-8',xml_declaration=True)
    ET.parse(output)
    return len(units)

if __name__=='__main__':
    import argparse
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output',type=Path,required=True)
    args=parser.parse_args()
    print(export(Path(__file__).resolve().parent,args.output))
