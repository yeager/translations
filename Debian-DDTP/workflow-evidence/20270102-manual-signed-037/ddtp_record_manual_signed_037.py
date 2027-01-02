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
 'libgtk-4-1': 'Compared GTK multi-platform GUI toolkit, widgets, project range and shared libraries.',
 'alsa-utils': 'Compared the complete tool list and roles: alsactl, alsaloop, alsamixer, alsaucm, amixer, amidi, playback and recording tools, sequencer tools, IEC958 and speaker-test; ALSA expansion retained.',
 'libcairo-script-interpreter2': 'Compared portable Cairo rendering, anti-aliasing, target backends and the script interpreter for execution traces.',
 'libgtk-4-common': 'Compared GTK widgets and project range, and the common files needed by the libraries.',
 'initramfs-tools-bin': 'Compared the unmkinitramfs program and unpacking an initramfs image.',
 'libprotobuf-c1': 'Compared structured-data serialization, XML comparison, generated code, language and stream support, compatibility with deployed programs and the C shared library.',
 'libxxf86vm1': 'Compared the XFree86 video-mode extension, timing control, xvidtune and both project URLs.',
 'libspeexdsp1': 'Compared low-bitrate voice compression, VoIP, complementary Vorbis music quality and derived DSP functions.',
 'libpulse-mainloop-glib0': 'Compared PulseAudio and its former name, supported platforms, ESD replacement, latency, mixing and resampling, native interface and glib2 support.',
 'libncurses6': 'Compared terminal-independent character-screen updates and libraries for programs compiled with ncurses.',
 'xdg-desktop-portal-gtk': 'Compared desktop independence, sandbox requests, GTK application/file/print dialogs and GNOME session/screenshot services.',
 'libunwind8': 'Compared the C API, call chains, callee-saved frames, non-local resumption, local and remote operation and shared libraries.',
}

def main():
    batch = ROOT / 'DDTP-manual-signed-audit-037.json'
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
    (ROOT/'DDTP-manual-signed-proof-037.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
    print('Recorded',len(out),'source comparisons; account approval unverified')
if __name__ == '__main__': main()
