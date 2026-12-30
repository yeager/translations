#!/usr/bin/env python3
"""Propose header-file terminology repairs for exact saved revisions, read-only."""
import argparse
import json
import re
import textwrap
from pathlib import Path
from ddtp_current_submitted_revisions import current_submitted_index
from ddtp_queue_correct_worker import candidate_sha
from ddtp_surface_language import issues
from ddtp_autonomous_intake import write_json

ROOT = Path(__file__).resolve().parent

def repair(row):
    source = row['original_short'] + '\n' + row['original_long']
    if not re.search(r'\bdevelopment headers\b', source, re.I):
        return None
    proposal = dict(row)
    for field in ('candidate_short', 'candidate_long'):
        value = row[field]
        def header_term(match):
            noun = 'headerfilerna' if match.group(1) else 'headerfiler'
            if match[0][0].isupper():
                noun = noun.capitalize()
            return noun + ' för utveckling'
        value = re.sub(r'\b(?:utvecklingshuvudfiler|utvecklingsrubriker)(na)?\b',
                       header_term, value, flags=re.I)
        proposal[field] = value
    if 'This module can be found at' in source:
        proposal['candidate_long'] = proposal['candidate_long'].replace(
            'Mellanlagret finns på', 'Modulen finns på')
    if 'resolution, rotation, and reflection' in source:
        proposal['candidate_long'] = proposal['candidate_long'].replace(
            'upplösning, storlek och rotation', 'upplösning, rotation och spegling')
    if 'libXss provides' in source:
        proposal['candidate_long'] = proposal['candidate_long'].replace('LibXss', 'libXss')
    if row['package'] == 'libx11-xcb-dev' and 'mix calls to both Xlib and XCB' in source:
        proposal['candidate_long'] = proposal['candidate_long'].replace(
            'kunder som utnyttjar', 'klienter som utnyttjar').replace(
            'blanda samtal till både Xlib och XCB', 'blanda anrop till både Xlib och XCB')
    if all(proposal[f] == row[f] for f in ('candidate_short', 'candidate_long')):
        return None
    lines = []
    for line in proposal['candidate_long'].splitlines():
        if len(line) > 80 and 'headerfiler för utveckling' in line:
            lines.extend(textwrap.wrap(line, width=79, subsequent_indent=' ',
                                       break_long_words=False, break_on_hyphens=False))
        else:
            lines.append(line)
    proposal['candidate_long'] = '\n'.join(lines)
    # Original review flags apply to the old revision only.
    for field in ('language_checked', 'second_pass_checked', 'third_pass_checked'):
        proposal[field] = False
    proposal['advisory_only'] = True
    proposal['review_stage'] = 'proposal_only'
    proposal['review_note'] = 'Terminologiförslag. Ny källjämförelse krävs.'
    return proposal

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output-dir', type=Path, default=ROOT)
    args = parser.parse_args()
    args.output_dir.mkdir(parents=True, exist_ok=True)
    _, rows = current_submitted_index(ROOT)
    from ddtp_live_observations import observed_revisions
    observations = observed_revisions(ROOT, rows)
    audit, proposals, provenance, reconciled = [], [], [], []
    for name, row in sorted(rows.items()):
        if name in observations:
            observed, proof = observations[name]
            reconciled.append(dict(package=name, source_sha256=proof['source_sha256'],
                previous_local_sha256=proof['previous_local_sha256'],
                observed_candidate_sha256=proof['candidate_sha256'],
                checked_at=proof['checked_at'], publication_verified=False))
            row = observed
        problems = issues(row)
        if problems:
            audit.append(dict(package=name, source_sha256=row['source_sha256'],
                              candidate_sha256=candidate_sha(row), issues=problems))
        proposal = repair(row)
        if proposal:
            proposals.append(proposal)
            provenance.append(dict(package=name, source_sha256=row['source_sha256'],
                previous_candidate_sha256=candidate_sha(row),
                proposed_candidate_sha256=candidate_sha(proposal),
                remaining_issues=issues(proposal)))
    write_json(args.output_dir/'DDTP-current-language-audit.json', audit)
    write_json(args.output_dir/'DDTP-live-observations.json', reconciled)
    write_json(args.output_dir/'DDTP-header-repair-proposals.json', proposals)
    write_json(args.output_dir/'DDTP-header-repair-provenance.json', provenance)
    print(f'{len(rows)} saved revisions checked; {len(audit)} flagged; '
          f'{len(proposals)} header proposals, {len(reconciled)} live observations, none approved')

if __name__ == '__main__':
    main()
