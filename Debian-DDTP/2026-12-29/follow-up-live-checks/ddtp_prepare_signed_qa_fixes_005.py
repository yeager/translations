#!/usr/bin/env python3
"""Prepare a source-aligned correction to an unrelated package paragraph."""
import json
from pathlib import Path
from ddtp_queue_correct_worker import candidate_sha, sha
from ddtp_send_parallel import validate

ROOT = Path(__file__).resolve().parent

def main():
    findings = json.loads((ROOT/'DDTP-signed-qa-triage.json').read_text())['findings']
    finding = next(f for f in findings if f['package']=='php8.6-imagick'
                   and f['status']=='requires_source_review')
    path = ROOT/'.ddtp-signed-qa'/finding['release_sha256']/finding['batch']
    row = next(r for r in json.loads(path.read_text()) if r['package']==finding['package'])
    if (sha(row['original_short'],row['original_long']) != finding['source_sha256']
        or candidate_sha(row) != finding['candidate_sha256']
        or row['original_short'] != 'Provides a wrapper to the ImageMagick library'
        or 'native php extension' not in row['original_long']):
        raise ValueError('Source changed')
    fixed = dict(row, candidate_short='Gränssnitt till ImageMagick-biblioteket',
                 candidate_long=' Imagick är ett inbyggt PHP-tillägg för att skapa och ändra\n bilder med ImageMagick-API:t.',
                 previous_sha256=candidate_sha(row), advisory_only=True,
                 language_checked=True, second_pass_checked=False,
                 review_note='Removed unrelated empty-package paragraph absent from source.')
    validate(fixed)
    (ROOT/'DDTP-signed-qa-fixes-005.json').write_text(json.dumps([fixed],ensure_ascii=False,indent=2)+'\n')

if __name__ == '__main__':
    main()
