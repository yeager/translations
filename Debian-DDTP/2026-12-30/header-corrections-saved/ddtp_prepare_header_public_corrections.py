#!/usr/bin/env python3
"""Prepare locally source-compared corrections for six exact public revisions."""
import json
import textwrap
from pathlib import Path
from ddtp_current_submitted_revisions import current_submitted_index
from ddtp_queue_correct_worker import candidate_sha, sha
from ddtp_autonomous_intake import write_json

ROOT = Path(__file__).resolve().parent
NOTES = {
    'libepoxy-dev': 'Function names and the developer knowledge requirement compared with the source.',
    'libnode-dev': 'Node.js, event-driven non-blocking I/O and header package checked against source.',
    'libp11-kit-dev': 'PKCS#11 module discovery and shared configuration checked against source.',
    'libpulse-dev': 'PulseAudio, ESD and development headers and libraries checked against source.',
    'libxss-dev': 'MIT-SCREEN-SAVER, library name and exact source URLs checked.',
    'libyaml-dev': 'YAML 1.1 parsing and emission, headers and static libraries checked.',
}

def main():
    _, old_rows = current_submitted_index(ROOT)
    proposals = {r['package']:r for r in json.loads(
        (ROOT/'DDTP-header-repair-proposals.json').read_text())}
    provenance = {r['package']:r for r in json.loads(
        (ROOT/'DDTP-header-repair-provenance.json').read_text())}
    preflight = {r['package']:r for r in map(json.loads,
        (ROOT/'DDTP-header-public-preflight.jsonl').read_text().splitlines())}
    rows, evidence = [], []
    for name, note in NOTES.items():
        old, row, p = old_rows[name], dict(proposals[name]), provenance[name]
        if (preflight[name]['status'] != 'previous_public'
            or sha(row['original_short'],row['original_long']) != p['source_sha256']
            or candidate_sha(old) != p['previous_candidate_sha256']
            or candidate_sha(row) != p['proposed_candidate_sha256']):
            raise ValueError('Revision changed: ' + name)
        if name == 'libepoxy-dev':
            row['candidate_long'] = row['candidate_long'].replace(
                'Det döljer komplexiteten', 'Det döljer komplexiteten').replace(
                'för programutvecklaren, som kan', 'för programutvecklaren, som med mycket små förkunskaper kan')
        if name == 'libpulse-dev':
            row['candidate_long'] = row['candidate_long'].replace('Huvudfiler och bibliotek',
                                                                'Headerfiler och bibliotek')
        if name == 'libp11-kit-dev':
            row['candidate_long'] = row['candidate_long'].replace(
                'gemensam\n konfigurationsstruktur', 'standardiserad\n konfigurationsstruktur')
        if name == 'libyaml-dev':
            row['candidate_short'] = 'Snabbt bibliotek för tolkning och generering av YAML 1.1 – utveckling'
        # Reflow prose only when needed. Preserve paragraph separators and URLs.
        lines = []
        for line in row['candidate_long'].splitlines():
            if len(line) > 80 and not line.strip().startswith(('http:', 'https:', 'git:')):
                lines.extend(textwrap.wrap(line,79,subsequent_indent=' ',
                                           break_long_words=False,break_on_hyphens=False))
            else:
                lines.append(line)
        row['candidate_long'] = '\n'.join(lines)
        row['review_stage'] = 'local_assistant_source_comparison'
        row['review_note'] = note
        row['advisory_only'] = True
        rows.append(row)
        evidence.append(dict(package=name,source_sha256=p['source_sha256'],
            previous_candidate_sha256=p['previous_candidate_sha256'],
            candidate_sha256=candidate_sha(row),method='local_assistant_source_comparison',
            note=note,approved=False))
    write_json(ROOT/'DDTP-header-public-corrections.json', rows)
    write_json(ROOT/'DDTP-header-public-correction-evidence.json', evidence)
    print('Prepared',len(rows),'source-compared corrections')

if __name__ == '__main__':
    main()
