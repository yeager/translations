#!/usr/bin/env python3
"""Record individually compared signed descriptions after validating their QA."""
import hashlib
import json
from pathlib import Path
from ddtp_queue_correct_worker import sha, candidate_sha
from ddtp_signed_published_sources import signed_pairs
from ddtp_queue_review_corrected import canon
from ddtp_build_debian_fallback import INDEX

ROOT = Path(__file__).resolve().parent
NOTES = {
    'libasound2-data': 'Compared ALSA driver configuration files and profiles, and the expanded ALSA name.',
    'libdav1d7': 'Compared AV1 decoding, cross-platform support, speed and correctness, subsampling, bit depth and the shared library.',
    'libxkbcommon-x11-0': 'Compared XKB keymap creation, direct X server queries, the add-on library and both project URLs.',
    'glib-networking-services': 'Compared D-Bus services used by GIO network extensions for actions in a separate process.',
    'glib-networking-common': 'Compared data files and translations for the GIO extensions in glib-networking.',
    'gvfs-libs': 'Compared separate mount processes, D-Bus, the GIO module, FUSE access for non-GIO applications and shared private functions.',
    'gvfs-daemons': 'Compared separate mount processes, D-Bus, GIO integration, FUSE access, the server and minimal backends.',
    'cpp': 'Compared macro processing before compilation, GCC separation and the default C preprocessor dependency package.',
}

def main():
    batch = ROOT / 'DDTP-manual-signed-audit-036.json'
    qa = json.loads(batch.with_name(batch.stem+'-alla-granskningar.json').read_text())
    assert qa['batch_sha256'] == hashlib.sha256(batch.read_bytes()).hexdigest()
    checks = {r['package']: r for r in qa['rows']}
    signed = signed_pairs()
    release = hashlib.sha256((INDEX/'InRelease').read_bytes()).hexdigest()
    out = []
    for r in json.loads(batch.read_text()):
        n = r['package']
        if n not in NOTES:
            continue
        s = signed[r['description_md5']]
        assert all(canon(r[k]) == canon(s[k]) for k in ('original_short','original_long','candidate_short','candidate_long'))
        q = checks[n]
        assert q['all_five_reports_current'] and not q['lint_errors']
        assert q['source_sha256'] == sha(r['original_short'],r['original_long'])
        assert q['candidate_sha256'] == candidate_sha(r)
        out.append(dict(package=n, description_md5=r['description_md5'], source_sha256=q['source_sha256'],
                        candidate_sha256=q['candidate_sha256'], release_sha256=release,
                        method='assistant_source_comparison', note=NOTES[n], account_approval=False))
    assert len(out) == len(NOTES)
    (ROOT/'DDTP-manual-signed-proof-036.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
    print('Recorded',len(out),'source comparisons; account approval unverified')
if __name__ == '__main__': main()
