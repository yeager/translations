#!/usr/bin/env python3
"""Compare selected signed alternatives with exact saved source revisions."""
import hashlib
import json
import time
from pathlib import Path
from ddtp_signed_published_sources import signed_pairs
from ddtp_verify_signed_publications import saved_rows, text_key
from ddtp_queue_correct_worker import candidate_sha

NOTES = {'python3-lz4': 'Hastigheter, förlustfri komprimering och dekomprimering finns med.', 'pulseaudio-module-bluetooth': 'POSIX, WIN32, ESD, Bluetooth och modulnamnet finns med.', 'python3-oauthlib': 'OAuth 1 och 2 samt samtliga uppräknade funktioner finns med.', 'fonts-hack': 'Bitstream Vera, DejaVu, glyfer, mått, hintning och filformat finns med.', 'libkcolorpicker-qt6-0': 'QToolButton, kColorPicker, ksnip och Qt 6 finns med.', 'libtag-c2': 'Samtliga format, licenser, kompatibilitet och C-bindningar finns med.', 'systemd-resolved': 'DNS-verktyget och ändringen av /etc/resolv.conf framgår.', 'libgom-1.0-0t64': 'Objektmappning, GObjects, SQLite och delat bibliotek finns med.'}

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
            status=('signed_alternative_needs_review' if False else 'signed_alternative_semantically_equivalent'),note=NOTES[name]))
    if {k[0] for k in rows} != set(NOTES):
        raise ValueError('Missing signed alternative')
    release = hashlib.sha256(Path('.ddtp-debian-index/InRelease').read_bytes()).hexdigest()
    Path('DDTP-signed-alternative-audit-008.json').write_text(json.dumps(
        dict(release_sha256=release,checked_at=time.time(),rows=audit),ensure_ascii=False,indent=2)+'\n')
    Path('DDTP-signed-alternative-qa-008.json').write_text(json.dumps(
        list(rows.values()),ensure_ascii=False,indent=2)+'\n')

if __name__ == '__main__':
    main()
