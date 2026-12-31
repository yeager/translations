#!/usr/bin/env python3
"""Compare selected signed alternatives with exact saved source revisions."""
import hashlib
import json
import time
from pathlib import Path
from ddtp_signed_published_sources import signed_pairs
from ddtp_verify_signed_publications import saved_rows, text_key
from ddtp_queue_correct_worker import candidate_sha

NOTES = {'libdbi-perl': 'Båda texterna anger DBI, DBD, SQL, webbtjänster och samtliga uppräknade databaser.', 'fail2ban': 'Loggsökvägar, brandväggar, aviseringsåtgärder och de rekommenderade paketen nftables, whois och python3-pyinotify finns med.', 'libqt6keychain1': 'Båda texterna anger KWallet, GNOME Keyring, fel eller uttrycklig begäran om okrypterad lagring samt Qt 6.', 'libxcb-dpms0': 'Båda texterna anger libxcb-dpms och samtliga fem XCB-fördelar.', 'python3-attr': 'Den signerade texten bevarar __repr__, jämförelsemetoder, initiering, MIT-licensen och Python 3.', 'libtaskmanager6': 'Båda texterna beskriver Plasma-varianterna, KCM, appletar och uppgiftshanterarens funktioner.', 'kwayland6-data': 'Båda texterna beskriver KWaylands Qt-baserade serverbibliotek runt Wayland.', 'nodejs': 'Den signerade texten bevarar händelsestyrd icke-blockerande I/O samt listan över serverbibliotek.', 'libxcb-xinerama0': 'Båda texterna anger libxcb-xinerama och samtliga fem XCB-fördelar.'}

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
            status='signed_alternative_semantically_equivalent',note=NOTES[name]))
    if {k[0] for k in rows} != set(NOTES):
        raise ValueError('Missing signed alternative')
    release = hashlib.sha256(Path('.ddtp-debian-index/InRelease').read_bytes()).hexdigest()
    Path('DDTP-signed-alternative-audit-005.json').write_text(json.dumps(
        dict(release_sha256=release,checked_at=time.time(),rows=audit),ensure_ascii=False,indent=2)+'\n')
    Path('DDTP-signed-alternative-qa-005.json').write_text(json.dumps(
        list(rows.values()),ensure_ascii=False,indent=2)+'\n')

if __name__ == '__main__':
    main()
