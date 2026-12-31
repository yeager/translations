#!/usr/bin/env python3
"""Run advisory five-tool QA on local workbench drafts without approving them."""
import hashlib
import json
import subprocess
import sys
from pathlib import Path
from ddtp_promote_workbench import wrap
from ddtp_alla_granskningar import covers

ROOT=Path(__file__).parent

def report_complete(report, output, entries, raw):
    """A completed report may contain lint errors. Keep those errors visible."""
    try:
        prior=json.loads(report.read_text())
        lint=json.loads(output.with_name(output.stem+'-l10n-lint.json').read_text())
        language=output.with_name(output.stem+'.sprakcheck.jsonl')
        terms=output.with_name(output.stem+'-terminologi.jsonl')
        if (prior.get('batch_sha256')!=hashlib.sha256(raw).hexdigest()
            or lint.get('batch_sha256')!=prior['batch_sha256']
            or prior.get('total')!=len(entries)
            or not covers(language,entries) or not covers(terms,entries)):
            return False
        rows={r['package']:r for r in prior['rows']}
        if len(rows)!=len(entries):return False
        for entry in entries:
            row=rows.get(entry['package'])
            if not row or row.get('source_sha256')!=entry.get('source_sha256'):
                return False
            tools=row.get('tools_current',{})
            if not all(tools.get(k) for k in ('svlang','hunspell-sv','swedish-tm','swedish-foss-terminology')):
                return False
        return True
    except (ValueError,OSError,KeyError):
        return False

def main():
    used={r['package'] for pattern in ('DDTP-batch-*-ready.json','DDTP-fullko-qa-*-approved.json')
          for path in ROOT.glob(pattern) for r in json.loads(path.read_text())}
    for path in sorted(ROOT.glob('DDTP-review-workbench-*.json')):
        rows=json.loads(path.read_text())
        for variant in ('local','ubuntu'):
            entries=[]
            for row in rows:
                if row['package'] in used or not row.get('live_source_checked'):continue
                short=row.get(variant+'_short');paras=row.get(variant+'_paragraphs')
                if not short or not paras:continue
                entries.append(dict(package=row['package'],description_id=row['description_id'],
                    original_short=row['original_short'],original_long=row['original_long'],
                    source_sha256=row['source_sha256'],candidate_short=short,
                    candidate_long='\n .\n'.join(wrap(p) for p in paras),
                    language_checked=False,second_pass_checked=False,advisory_only=True,
                    workbench=path.name))
            if not entries:continue
            raw=(json.dumps(entries,ensure_ascii=False,indent=2)+'\n').encode()
            token=hashlib.sha256(raw).hexdigest()[:12]
            output=ROOT/f'DDTP-advisory-{variant}-{path.stem.removeprefix("DDTP-review-workbench-")}-{token}.json'
            report=output.with_name(output.stem+'-alla-granskningar.json')
            if report.exists() and report_complete(report,output,entries,raw):
                continue
            if not output.exists():
                with output.open('xb') as f:f.write(raw)
            subprocess.run([sys.executable,str(ROOT/'ddtp_alla_granskningar.py'),str(output),'--reuse'],
                           cwd=ROOT,check=True)

if __name__=='__main__':main()
