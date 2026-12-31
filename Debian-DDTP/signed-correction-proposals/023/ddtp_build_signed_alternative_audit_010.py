#!/usr/bin/env python3
"""Compare selected signed alternatives with exact saved source revisions."""
import hashlib
import json
import time
from pathlib import Path
from ddtp_signed_published_sources import signed_pairs
from ddtp_verify_signed_publications import saved_rows, text_key
from ddtp_queue_correct_worker import candidate_sha

NOTES = {'libx11-dev': 'Xlib, headerfiler, libx11-6 och länkar finns med.', 'libkf5newstuff5': 'Extra mening om datafiler saknas i källan.', 'libkf5parts5': 'Extra mening om datafiler saknas i källan.', 'libkf5notifyconfig5': 'Extra mening om datafiler saknas i källan.', 'libsm-dev': 'Sessionshantering, libsm6 och modulens adress finns med.', 'libxrandr-dev': 'RandR, bildskärmsegenskaper, libxrandr2 och länkar finns med.', 'libxfce4util-bin': 'Programnamnet och dess funktion finns med.'}

def main():
    report = json.loads(Path('DDTP-signed-exact-publication.json').read_text())
    statuses = {(r['package'],r['source_sha256'],r['candidate_sha256']):r['status']
                for r in report['rows']}
    signed = signed_pairs()
    saved = saved_rows(Path('.'))
    rows, audit = {}, []
    for key, old in saved.items():
        name, source, old_hash = key
        if name not in NOTES or statuses.get(key) != 'signed_other_translation':
            continue
        matches = [r for r in signed.values() if r['package'] == name and
                   text_key(r['original_short'],r['original_long']) ==
                   text_key(old['original_short'],old['original_long'])]
        if len(matches) != 1:
            continue
        row = dict(matches[0],language_checked=True,live_source_checked=True,advisory_only=True)
        if text_key(row['candidate_short'],row['candidate_long']) == text_key(old['candidate_short'],old['candidate_long']):
            continue
        rows[(name,source)] = row
        audit.append(dict(package=name,description_md5=row['description_md5'],
            source_sha256=source,saved_candidate_sha256=old_hash,
            signed_candidate_sha256=candidate_sha(row),
            status=('signed_alternative_needs_review' if name in ('libkf5newstuff5','libkf5parts5','libkf5notifyconfig5') else 'signed_alternative_semantically_equivalent'),note=NOTES[name]))
    if {k[0] for k in rows} != set(NOTES):
        raise ValueError('Missing signed alternative')
    release = hashlib.sha256(Path('.ddtp-debian-index/InRelease').read_bytes()).hexdigest()
    Path('DDTP-signed-alternative-audit-010.json').write_text(json.dumps(
        dict(release_sha256=release,checked_at=time.time(),rows=audit),ensure_ascii=False,indent=2)+'\n')
    Path('DDTP-signed-alternative-qa-010.json').write_text(json.dumps(
        list(rows.values()),ensure_ascii=False,indent=2)+'\n')

if __name__ == '__main__':
    main()
