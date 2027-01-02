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
 'libxkbfile1': 'Compared XKB description file reading and manipulation, X11 and both project URLs.',
 'libgstreamer-plugins-bad1.0-0': 'Compared streaming filter graphs, real-time processing, plugins, quality and maintenance caveats, shared libraries and unstable API.',
 'plymouth': 'Compared boot I/O multiplexing, graphical animation, log redirection, password prompts and the text-mode framework.',
 'libmtp-common': 'Compared POSIX MTP support, MTP Basic, media transfer over USB and the udev rules file.',
 'dracut-install': 'Compared event-driven initramfs infrastructure and the dracut-install command.',
 'python3-cups': 'Compared Python 3 bindings for the CUPS 2+ API and the requirement for a running CUPS service.',
 'libpipewire-0.3-modules': 'Compared multimedia pipelines, audio/video sources, multiplexing and graphs, modules and dependency guidance.',
 'libxmlb2': 'Compared structured binary XML, deduplicated strings including NULs, mmap, XPath and minimal allocation/copying.',
 'pipewire-bin': 'Compared audio/video pipelines and graphs, server and command-line utilities, and dependency guidance.',
 'libnewt0.52': 'Compared the slang-based text toolkit, widgets, scrolling, nested forms and shared library.',
 'fonts-dejavu-mono': 'Compared Vera style, Unicode and MES coverage, font variants, monospaced-only package and screen/print use.',
 'libplymouth5': 'Compared early boot, root filesystem timing, graphical animation and shared libraries.',
 'pipewire': 'Compared audio/video pipelines and graphs, architecture-matched metapackage and on-demand systemd user service.',
 'python3-cupshelpers': 'Compared system-config-printer Python utilities and application development around CUPS bindings.',
 'libmpfr6': 'Compared multiple precision, correct rounding, efficiency, defined semantics and IEEE-754 double precision.',
 'xdg-user-dirs': 'Compared known directories, localization, early login, defaults, home directory and XDG_CONFIG_HOME configuration.',
}

def main():
    batch = ROOT / 'DDTP-manual-signed-audit-038.json'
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
    (ROOT/'DDTP-manual-signed-proof-038.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
    print('Recorded',len(out),'source comparisons; account approval unverified')
if __name__ == '__main__': main()
