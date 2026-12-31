#!/usr/bin/env python3
"""Compare selected signed alternatives with exact saved source revisions."""
import hashlib
import json
import time
from pathlib import Path
from ddtp_signed_published_sources import signed_pairs
from ddtp_verify_signed_publications import saved_rows, text_key
from ddtp_queue_correct_worker import candidate_sha

NOTES = {'libimobiledevice-1.0-6': 'Båda texterna anger Apple-enheterna, de Apple-specifika USB-protokollen och att biblioteket inte är beroende av Apples bibliotek.', 'pciutils': 'Båda texterna beskriver undersökning och konfiguration av PCI-enheter samt libpci:s åtkomst till konfigurationsutrymmet.', 'openssh-sftp-server': 'Den signerade texten bevarar SSH- och SFTP-funktionerna, dropbear, protokollrevision 3 och referensadressen.', 'fonts-urw-base35': 'Samtliga elva typsnittsnamn, filformat, alias och hänvisningar till andra typsnittspaket finns med.', 'libges-1.0-0': 'Båda texterna beskriver GStreamer/NLE:s strömnivå, utvecklarens behov och GES-klasserna. Den signerade texten kan förenklas stilistiskt.', 'tmux': 'Båda texterna beskriver sessioner, klienter, socket i /tmp, kommandogränssnittet och tangentbordslayouterna.', 'libkf6statusnotifieritem-data': 'Båda texterna anger ramverket för Status Notifier Items och paketets datafiler.', 'libinih1': 'Båda texterna bevarar C, ConfigParser, RFC 822 och formatet name: value.', 'libaprutil1t64': 'Båda texterna beskriver APR:s plattformsgränssnitt samt databasåtkomst och XML-tolkning i APR Util.', 'powerdevil-data': 'Båda texterna anger PowerDevils roll för Plasma och att tjänsten bara hanterar vissa maskinvaruinteraktioner.'}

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
    Path('DDTP-signed-alternative-audit-004.json').write_text(json.dumps(
        dict(release_sha256=release,checked_at=time.time(),rows=audit),ensure_ascii=False,indent=2)+'\n')
    Path('DDTP-signed-alternative-qa-004.json').write_text(json.dumps(
        list(rows.values()),ensure_ascii=False,indent=2)+'\n')

if __name__ == '__main__':
    main()
