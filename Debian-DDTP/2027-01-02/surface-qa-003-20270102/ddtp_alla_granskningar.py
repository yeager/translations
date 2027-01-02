#!/usr/bin/env python3
"""Run five advisory QA tools and produce one hash-bound DDTP report."""

import argparse
import hashlib
import json
import os
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).parent


def sha(text):
    return hashlib.sha256(text.encode()).hexdigest()


def jsonl(path):
    rows={}
    if not path.exists():return rows
    with path.open() as stream:
        for line in stream:
            try:
                row=json.loads(line)
                rows[row['package']]=row
            except (ValueError,KeyError):
                continue  # An interrupted checkpoint may end in a partial line.
    return rows


def covers(path, entries, language=False):
    rows=jsonl(path)
    for entry in entries:
        row=rows.get(entry['package'])
        if (not row or row.get('tool_error')
            or row.get('source_sha256')!=entry.get('source_sha256')
            or row.get('candidate_sha256')!=sha(entry['candidate_short']+'\n'+entry['candidate_long'])):
            return False
    return True


def run(*arguments, timeout=900):
    call = subprocess.run([sys.executable, *map(str, arguments)], cwd=ROOT,
                          capture_output=True, text=True, timeout=timeout)
    if call.returncode:
        raise RuntimeError(f"{arguments[0]}: {call.stderr[-500:]}")


def lint_report_current(path, batch_sha):
    """Reuse only reports for this exact batch and current linter revision."""
    try:
        report = json.loads(path.read_text())
        from linta_ddtp_batch import LINTER
        revision = subprocess.check_output(
            ["git", "-C", str(LINTER.parent), "rev-parse", "HEAD"], text=True).strip()
        return (report.get("batch_sha256") == batch_sha
                and report.get("linter_revision") == revision
                and isinstance(report.get("issues"), list))
    except (OSError, ValueError, subprocess.SubprocessError):
        return False


def ddtp_memory_current(term_path):
    """Recheck terminology suggestions when the signed DDTP memory changes."""
    from ddtp_terminology_qa import DDTP_TM_ROOT
    memory = DDTP_TM_ROOT / 'sv-ddtp.tmx'
    if not memory.exists():
        return True
    try:
        manifest = json.loads(term_path.with_suffix('.sources.json').read_text())
        resources = {r['file']: r['sha256'] for r in manifest['resources']}
        return resources.get(str(memory)) == hashlib.sha256(memory.read_bytes()).hexdigest()
    except (OSError, ValueError, KeyError, TypeError):
        return False


def surface_validation_error(entry):
    """Run submission surface checks without asserting semantic approval."""
    from ddtp_send_parallel import validate
    try:
        validate(dict(entry, language_checked=True))
    except ValueError as exc:
        return str(exc)
    return None


def review(batch, reuse=False):
    batch = batch.resolve()
    raw = batch.read_bytes()
    entries = json.loads(raw)
    if len({entry['package'] for entry in entries}) != len(entries):
        raise ValueError('QA batches must contain one revision per package')
    language_path = batch.with_name(batch.stem + '.sprakcheck.jsonl')
    term_path = batch.with_name(batch.stem.replace('-ready', '') + '-terminologi.jsonl')
    lint_path = batch.with_name(batch.stem + '-l10n-lint.json')
    eligible=[e for e in entries if (e.get('language_checked') or e.get('advisory_only')) and e.get('candidate_long')]
    if not reuse or not covers(language_path, eligible):
        # A resumed language pass checkpoints each entry. Large batches can
        # legitimately take longer than the ordinary 15-minute tool limit.
        run(ROOT/'ddtp_svensk_sprakcheck.py', batch, *(['--resume'] if reuse else []),
            timeout=None if reuse else 900)
    if not reuse or not covers(term_path, entries) or not ddtp_memory_current(term_path):
        run(ROOT/'ddtp_terminology_qa.py', batch, '--output', term_path,
            timeout=None if reuse else 900)
    if not reuse or not lint_report_current(lint_path, hashlib.sha256(raw).hexdigest()):
        run(ROOT/'linta_ddtp_batch.py', batch, timeout=None if reuse else 900)
    language, terms = jsonl(language_path), jsonl(term_path)
    lint = json.loads(lint_path.read_text())
    if lint['batch_sha256'] != hashlib.sha256(raw).hexdigest():
        raise RuntimeError('l10n-lint report does not match batch')
    lint_by_package = {}
    for issue in lint['issues']:
        lint_by_package.setdefault(issue.get('package', ''), []).append(issue)
    rows = []
    for entry in entries:
        name = entry['package']
        candidate_sha = sha(entry['candidate_short']+'\n'+entry['candidate_long'])
        lang, term = language.get(name), terms.get(name)
        lang_current = bool(lang and not lang.get('tool_error') and lang.get('source_sha256')==entry.get('source_sha256')
                            and lang.get('candidate_sha256')==candidate_sha)
        term_current = bool(term and term.get('source_sha256')==entry.get('source_sha256')
                            and term.get('candidate_sha256')==candidate_sha)
        issues = lint_by_package.get(name, [])
        errors = [i for i in issues if i['severity']=='error']
        tools = {'svlang':lang_current, 'hunspell-sv':lang_current,
                 'swedish-tm':term_current, 'l10n-lint':not errors,
                 'swedish-foss-terminology':term_current}
        rows.append({'package':name,'description_id':entry.get('description_id'),
                     'source_sha256':entry.get('source_sha256'),
                     'candidate_sha256':candidate_sha,'tools_current':tools,
                     'all_five_reports_current':all(tools.values()),
                     'qa_passes':{key:entry.get(key) is True for key in
                                  ('language_checked','second_pass_checked',
                                   'third_pass_checked','fourth_pass_checked')},
                     'live_source_checked':entry.get('live_source_checked') is True,
                     'lint_errors':errors,
                     'lint_warnings':[i for i in issues if i['severity']=='warning'],
                     'surface_validation_error':surface_validation_error(entry),
                     'svlang':lang.get('svlang') if lang_current else None,
                     'hunspell_unknown':lang.get('hunspell_unknown') if lang_current else None,
                     'term_suggestions':term.get('term_suggestions') if term_current else None,
                     'tm_suggestions':term.get('tm_suggestions') if term_current else None})
    return {'batch':batch.name,'batch_sha256':hashlib.sha256(raw).hexdigest(),
            'advisory_only':True,'autoapproved':False,
            'tools':['svlang','hunspell-sv','swedish-tm','l10n-lint',
                     'swedish-foss-terminology'],
            'linter_revision':lint['linter_revision'],'total':len(rows),
            'all_five_reports_current':sum(r['all_five_reports_current'] for r in rows),
            'surface_validation_errors':sum(bool(r['surface_validation_error']) for r in rows),
            'lint_errors':lint['errors'],'lint_warnings':lint['warnings'],'rows':rows}


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('batches',nargs='+',type=Path)
    ap.add_argument('--reuse',action='store_true',help='Reuse hash-checked language and terminology results')
    args=ap.parse_args()
    for batch in args.batches:
        report=review(batch,args.reuse)
        output=batch.with_name(batch.stem+'-alla-granskningar.json')
        temporary=output.with_name(output.name+'.'+str(os.getpid())+'.tmp')
        temporary.write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
        temporary.replace(output)
        print(f"{batch.name}: {report['all_five_reports_current']}/{report['total']} "
              f"current five-tool reports, {report['lint_errors']} lint errors")


if __name__=='__main__':
    main()
