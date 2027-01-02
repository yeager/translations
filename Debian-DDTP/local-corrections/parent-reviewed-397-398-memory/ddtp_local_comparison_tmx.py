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


def exclude_rejected_agent_units(output, root):
    """Prevent other exports from reintroducing a flagged bilingual pair."""
    rejected = rejected_agent_revisions(root)
    if not rejected:
        return 0
    pairs = set()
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
