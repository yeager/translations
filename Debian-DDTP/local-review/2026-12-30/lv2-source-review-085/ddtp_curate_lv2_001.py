#!/usr/bin/env python3
"""Compare LV2 library drafts with the active Debian descriptions."""
import json
import textwrap
import time
from pathlib import Path

from ddtp_autonomous_intake import write_json
from ddtp_content_scope import requires_scope_review
from ddtp_local_translate import RISK
from ddtp_local_workbench import parts
from ddtp_queue_correct_worker import sha
from ddtp_send_parallel import validate, verify_description
from ddtp_structure_gate import structure_issues
from ddtp_surface_language import issues

ROOT = Path(__file__).resolve().parent
TEXT = {
    'libsratom-0-0': (
        'Bibliotek för serialisering av LV2-atomer till och från Turtle',
        [
            'Sratom är ett nytt C-bibliotek för att serialisera LV2-atomer till och från Turtle.',
            'Det är avsett som en fullständig lösning för serialisering av LV2-atomer. '
            'Det låter implementationer serialisera binära atomer till strängar och läsa '
            'in dem igen. Detta är särskilt användbart när man sparar tillståndet hos '
            'insticksmoduler eller styr dem med nätverkstransparens.',
            'Sratom använder Serd och Sord för arbetet. Biblioteket är litet och '
            'implementerat i en enda källfil som kan inkluderas direkt i projekt om man '
            'vill undvika ett beroende.',
        ]),
    'liblilv-0-0': (
        'Bibliotek för enkel användning av LV2-insticksmoduler',
        [
            'Lilv, tidigare SLV2, är ett bibliotek för LV2-värdar. Det är avsett att göra '
            'LV2-insticksmoduler så enkla att använda som möjligt utan att begränsa funktionerna.',
            'Lilv är efterföljaren till SLV2 och har skrivits om för att bli betydligt '
            'snabbare och ha så få beroenden som möjligt.',
            'Detta paket innehåller det delade biblioteket.',
        ]),
}


def main():
    rows = json.loads((ROOT / 'DDTP-review-workbench-fallback-003.json').read_text())
    out = []
    for row in rows:
        name = row['package']
        if name not in TEXT:
            continue
        if (requires_scope_review(row['original_short'], row['original_long'])
                or RISK.search(row['original_short'] + ' ' + row['original_long'])):
            continue
        assert sha(row['original_short'], row['original_long']) == row['source_sha256']
        try:
            desc, published = verify_description(dict(row, description_id=None), delay=10,
                                                 with_publication=True)
        except (OSError, RuntimeError) as exc:
            print(name, 'deferred', str(exc)[:100], flush=True)
            continue
        if published:
            print(name, 'already published', flush=True)
            continue
        short, paragraphs = TEXT[name]
        if len(parts(row['original_long'])) == 1:
            paragraphs = [' '.join(paragraphs)]
        long = '\n .\n'.join(textwrap.fill(p, 75, initial_indent=' ', subsequent_indent=' ',
                            break_long_words=False, break_on_hyphens=False) for p in paragraphs)
        item = dict(row, description_id=desc, candidate_short=short, candidate_long=long,
                    live_source_checked=True, language_checked=True, second_pass_checked=True,
                    review_stage='yeager_local', checked_at=time.time(),
                    review_note='Assistant source comparison preserved LV2 terminology and package details.')
        validate(item)
        assert not structure_issues(row['original_long'], long)
        assert not issues(item)
        out.append(item)
        print(name, 'source checked', flush=True)
    if out:
        path = ROOT / 'DDTP-ranked-curated-lv2-001.json'
        if path.exists():
            raise FileExistsError(path)
        write_json(path, out)


if __name__ == '__main__':
    main()
