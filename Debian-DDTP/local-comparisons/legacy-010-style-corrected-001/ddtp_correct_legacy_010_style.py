#!/usr/bin/env python3
"""Prepare seven exact legacy 010 style corrections for separate review."""
import json
import re
import textwrap
from pathlib import Path

from ddtp_bind_model_pending_review import digest
from ddtp_build_debian_fallback import INDEX
from ddtp_local_workbench import parts
from ddtp_queue_correct_worker import candidate_sha, sha
from ddtp_structure_gate import structure_issues

ROOT = Path(__file__).resolve().parent
SOURCE = ROOT / 'DDTP-legacy-independent-010.json'
REVIEW = ROOT / 'malin-independent-legacy-010.json'
OUT = ROOT / 'DDTP-legacy-010-style-corrected-001-v2.json'
CAPITALIZE = {
    'libnglib-6.2t64', 'libupnp22', 'libgcc-s1-armhf-cross',
    'libgnuradio-funcube3.10.0', 'libboost1.92-dev',
}
NAMES = (*sorted(CAPITALIZE), 'libgraphviz-dev', 'libbiblio-endnotestyle-perl')


def correct(old):
    name = old['package']
    short, long = old['candidate_short'], old['candidate_long']
    if name in CAPITALIZE:
        assert short[0].islower()
        short = short[0].upper() + short[1:]
        if name == 'libupnp22':
            before = 'Det portabla utvecklingspaketet för UPnP-enheter'
            assert long.count(before) == 1
            long = long.replace(before, 'Det portabla utvecklingspaketet (SDK) för UPnP-enheter', 1)
    elif name == 'libgraphviz-dev':
        before = 'Observera att en användare av Graphviz'
        assert long.count(before) == 1
        long = long.replace(before, 'Observera: En användare av Graphviz', 1)
    elif name == 'libbiblio-endnotestyle-perl':
        before = 'Objektets enda syfte är att mellanlagra'
        assert long.count(before) == 1 and long.rstrip().endswith('funktion.')
        long = long.replace(before, '(Objektets enda syfte är att mellanlagra', 1)
        long, count = re.subn(r'I övrigt hade\s+gränssnittet',
                              'I övrigt hade API:et', long, count=1)
        assert count == 1
        long = long.rstrip() + ')'
    else:
        raise ValueError(name)
    if long != old['candidate_long']:
        long = '\n .\n'.join(textwrap.fill(p, width=78, initial_indent=' ',
            subsequent_indent=' ', break_long_words=False, break_on_hyphens=False)
            for p in parts(long))
    assert not structure_issues(old['original_long'], long)
    return short, long


def main():
    review = json.loads(REVIEW.read_text())
    assert review['batch_sha256'] == digest(SOURCE)
    findings = {r['package']: r for r in review['rows']}
    source = {r['package']: r for r in json.loads(SOURCE.read_text())}
    out = []
    for name in NAMES:
        old, finding = source[name], findings[name]
        assert finding['verdict'] == 'equivalent'
        assert finding['source_sha256'] == old['source_sha256']
        assert finding['candidate_sha256'] == candidate_sha(old)
        assert sha(old['original_short'], old['original_long']) == old['source_sha256']
        short, long = correct(old)
        out.append(dict(old, candidate_short=short, candidate_long=long,
            local_short=short, structured_candidate_long=long,
            structured_source_sha256=old['source_sha256'],
            structured_candidate_sha256=sha(short, long),
            language_checked=True, second_pass_checked=False, advisory_only=True,
            signed_release_sha256=digest(INDEX / 'InRelease'),
            previous_candidate_sha256=candidate_sha(old),
            provenance='Exact style correction of independently reviewed legacy 010'))
    with OUT.open('x') as stream:
        json.dump(out, stream, ensure_ascii=False, indent=2)
        stream.write('\n')
    print('Prepared', len(out), 'exact style corrections')


if __name__ == '__main__':
    main()
