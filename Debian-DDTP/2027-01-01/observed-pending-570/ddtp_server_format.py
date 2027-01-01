"""Recognize only DDTSS's removal of an empty line before a paragraph separator."""
import re
from ddtp_send_parallel import normalized, digest

def canonical_separator(text):
    text=text.replace('\r\n','\n')
    # DDTSS renders a blank paragraph break as a dot-only separator.
    text=re.sub(r'\n[ \t]*\n',r'\n.\n',text)
    return normalized(text)


def format_equivalent(short_a,long_a,short_b,long_b):
    return (normalized(short_a)==normalized(short_b)
            and canonical_separator(long_a)==canonical_separator(long_b))

def live_candidate_matches(item,page):
    actual=digest(page['short_trans'],page['long_trans'])
    expected=digest(item['candidate_short'],item['candidate_long'])
    if actual==expected:return True
    # DDTSS may rewrap prose. For an independently observed pending revision,
    # allow only whitespace reflow within unchanged paragraphs.
    from ddtp_observed_pending import observations
    from pathlib import Path
    for row, _ in observations(Path(__file__).resolve().parent):
        if (row['package']==item['package'] and row['source_sha256']==item['source_sha256']
            and digest(row['candidate_short'],row['candidate_long'])==expected):
            return prose_reflow_equivalent(item,page)
    # A recorded live hash binds any accepted server formatting to this exact revision.
    from pathlib import Path
    import json
    journal=Path(__file__).with_name('DDTP-archive-yeager-submissions.jsonl')
    if not journal.exists():return False
    for line in reversed(journal.read_text().splitlines()):
        row=json.loads(line)
        if (row.get('package')==item['package'] and row.get('status')=='saved_verified'
            and row.get('candidate_sha256')==expected and row.get('live_candidate_sha256')==actual
            and row.get('source_sha256')==item['source_sha256']):
            return format_equivalent(item['candidate_short'],item['candidate_long'],
                                     page['short_trans'],page['long_trans'])
    return False


def prose_reflow_equivalent(item,page):
    from ddtp_queue_review_corrected import canon
    def prose(text):
        # Preserve structured lists and preformatted blocks exactly.
        return not any(re.match(r'^\s*(?:[-*+]\s|\d+[.)]\s|\|)', line)
                       or line.startswith('    ') for line in text.splitlines())
    return (prose(item['candidate_long']) and prose(page['long_trans'])
            and canon(item['candidate_short'])==canon(page['short_trans'])
            and canon(item['candidate_long'])==canon(page['long_trans']))
