#!/usr/bin/env python3
"""Propose header-file terminology repairs for exact saved revisions, read-only."""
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
        for old in ('utvecklingshuvudfiler', 'utvecklingsrubriker'):
            value = re.sub(r'\b' + old + r'\b', lambda m: ('Headerfiler' if m[0][0].isupper() else 'headerfiler') + ' för utveckling', value, flags=re.I)
        proposal[field] = value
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
    _, rows = current_submitted_index(ROOT)
    audit, proposals, provenance = [], [], []
    for name, row in sorted(rows.items()):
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
    write_json(ROOT/'DDTP-current-language-audit.json', audit)
    write_json(ROOT/'DDTP-header-repair-proposals.json', proposals)
    write_json(ROOT/'DDTP-header-repair-provenance.json', provenance)
    print(f'{len(rows)} saved revisions checked; {len(audit)} flagged; '
          f'{len(proposals)} header proposals, none approved')

if __name__ == '__main__':
    main()
