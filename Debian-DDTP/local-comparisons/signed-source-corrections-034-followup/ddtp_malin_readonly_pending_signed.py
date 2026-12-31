#!/usr/bin/env python3
"""Read the exact pending revision in the Malin session without voting."""
import json
import time
from pathlib import Path
from ddtp_queue_correct_worker import dc, candidate_sha, sha, append
from ddtp_queue_review_corrected import canon, queue_item, count

ROOT = Path(__file__).resolve().parent
NOTES = {
    'libkf5notifications5': 'The source covers KNotification, feedback and persistent events. The Swedish preserves these. The extra translation-files paragraph was absent from the source.',
    'libkf6unitconversion6': 'The Swedish preserves the library helping applications convert values between measurement units. The extra translations paragraph was absent from the source.',
    'libkf5newstuff5': 'The Swedish preserves downloading and sharing additional application data. The extra data-files paragraph was absent from the source.',
    'libkf5parts5': 'The Swedish preserves the document-centric plugin system and advanced user-interface components. The extra data-files paragraph was absent from the source.',
    'libkf5notifyconfig5': 'The Swedish preserves KNotify configuration classes for an event. The extra data-files paragraph was absent from the source.',
    'clamav-freshclam': 'The Swedish preserves freshclam, automated database updates and intermittent connectivity. The system-account paragraph was absent from the source.',
    'php8.6-imagick': 'The Swedish preserves the native PHP extension and ImageMagick API. The empty-package paragraph was absent from the source.',
    'dbus-session-bus-common': 'The Swedish preserves the session bus configuration, reference implementation, dbus-broker reimplementation and recommended virtual package. The complexity comparison is explicit.',
    'aptitude': 'The Swedish preserves the listed package-manager features and the Y2K joke. The extra data and translations paragraph was absent from the source.',
}


def main():
    batches = {'DDTP-signed-qa-fixes-032.json': '25734e0d69707426db0829cd6a5af3cd55c52c149901741ab026090d389e1cb7', 'DDTP-signed-qa-fixes-033.json': 'd45f48858bf9103f473f9e5f2e7bfa9c38e9ecd0842e0db23f50a0f7a37a011f'}
    batches['DDTP-signed-qa-fixes-034.json'] = '659b2e29296679f91517380fb4464929ded235ec540bee32f46952a00a796f98'
    events = [json.loads(l) for l in (ROOT / 'DDTP-signed-correction-queue.jsonl').read_text().splitlines()]
    writes = [json.loads(l) for l in (ROOT / 'DDTP-signed-force-submissions.jsonl').read_text().splitlines()]
    dc._XDG = Path.home() / '.config/ddtp-translate/accounts/malin'
    client = dc.DDTSSClient('sv')
    if not client.is_logged_in('malin'):
        raise RuntimeError('Malin session unavailable')
    log = ROOT / 'DDTP-postsave-malin-assistant-checks.jsonl'
    previous = {(r.get('package'), r.get('source_sha256'), r.get('candidate_sha256'))
                for r in map(json.loads, log.read_text().splitlines()) if r.get('status') == 'equivalent'}
    import hashlib
    for batch, digest in batches.items():
        raw = (ROOT / batch).read_bytes()
        if hashlib.sha256(raw).hexdigest() != digest:
            raise ValueError('Reviewed batch changed: ' + batch)
        rows = json.loads(raw)
        for row in rows:
            name, source, candidate = row['package'], row['source_sha256'], candidate_sha(row)
            assert sha(row['original_short'], row['original_long']) == source
            if (name, source, candidate) in previous:
                continue
            if not (any(e.get('package') == name and e.get('batch') == batch
                        and e.get('status') in ('pending_exact', 'saved_verified') for e in events)
                    or any((e.get('package'), e.get('source_sha256'), e.get('candidate_sha256'), e.get('status'))
                           == (name, source, candidate, 'saved_verified') for e in writes)):
                continue
            queue = queue_item(client, name)
            if not queue:
                print(name, 'queue changed; deferred', flush=True)
                continue
            page = client.get_review_page(name)
            fields = (('short_orig', 'original_short'), ('long_orig', 'original_long'),
                      ('short_trans', 'candidate_short'), ('long_trans', 'candidate_long'))
            if page['owner'] != 'yeager' or any(canon(page[a]) != canon(row[b]) for a, b in fields):
                print(name, 'revision changed; deferred', flush=True)
                continue
            append(ROOT / 'DDTP-postsave-malin-assistant-checks.jsonl',
                   dict(package=name, source_sha256=source, candidate_sha256=candidate,
                        method='assistant_manual_source_comparison', account_session='malin',
                        status='equivalent', note=NOTES[name] + ' No vote cast.', timestamp=time.time()))
            print(name, 'separate source comparison recorded', flush=True)
            time.sleep(15)


if __name__ == '__main__':
    main()
