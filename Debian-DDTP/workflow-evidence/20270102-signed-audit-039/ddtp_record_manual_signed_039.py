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
 'libcairo-gobject2': 'Compared Cairo vector rendering, anti-aliasing, backends and GObject wrapper types. Swedish Cairos is the genitive of Cairo.',
 'libcolord2': 'Compared device colour profiles, D-Bus API, persistent storage, session policy and the GObject library. Runtime describes the library package.',
 'python3-dbus': 'Compared the message bus, raw sockets and CORBA comparison, Python 3 interface and reference to the dbus description.',
 'libgudev-1.0-0': 'Compared GObject wrapper functionality, libudev use and introspection for other languages. Omslagsbibliotek denotes a wrapper library.',
 'libphp-phpmailer': 'Compared PHP mail limitations, SMTP, recipients, MIME encodings, authentication names, language count and signing formats.',
}

def main():
    batch = ROOT / 'DDTP-manual-signed-audit-039.json'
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
    (ROOT/'DDTP-manual-signed-proof-039.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
    print('Recorded',len(out),'source comparisons; account approval unverified')
if __name__ == '__main__': main()
