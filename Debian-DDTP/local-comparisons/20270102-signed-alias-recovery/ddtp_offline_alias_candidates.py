"""Reuse unreviewed fallback drafts for identical signed English descriptions."""
from collections import defaultdict
import hashlib

from ddtp_local_workbench import collapse, parts
from ddtp_queue_correct_worker import sha


def candidates(refs, signed_records, ranks, excluded_md5):
    """Yield one unreviewed candidate per exact source, in Popcon order.

    refs maps (description_md5, original_package) to validated draft/reference
    pairs. Package aliases never inherit review or live submission evidence.
    """
    by_md5 = defaultdict(list)
    for (md5, package), (draft, ref) in refs.items():
        by_md5[md5].append((package, draft, ref))
    wanted = {}
    for package, rank, md5 in ranks:
        if md5 not in excluded_md5:
            wanted[package, md5] = rank
    result = []
    for md5, package, lines in signed_records:
        rank = wanted.get((package, md5))
        if rank is None or md5 not in by_md5 or not lines or not lines[0].startswith('Description-en: '):
            continue
        short, long = lines[0].split(': ', 1)[1], '\n'.join(lines[1:])
        if hashlib.md5((short+'\n'+long+'\n').encode()).hexdigest() != md5:
            continue
        for origin, draft, ref in sorted(by_md5[md5], key=lambda x: x[0]):
            if short != draft['original_short'] or parts(long) != list(map(collapse, draft['original_paragraphs'])):
                continue
            result.append(dict(package=package, popcon_rank=rank, description_md5=md5,
                description_id=None, original_short=short, original_long=long,
                source_sha256=sha(short, long), local_short=ref['candidate_short'],
                local_paragraphs=ref['candidate_paragraphs'], live_source_checked=False,
                language_checked=False, second_pass_checked=False, draft_origin_package=origin))
            break
    seen = set()
    for row in sorted(result, key=lambda r: (r['popcon_rank'], r['package'])):
        if row['description_md5'] not in seen:
            seen.add(row['description_md5'])
            yield row
