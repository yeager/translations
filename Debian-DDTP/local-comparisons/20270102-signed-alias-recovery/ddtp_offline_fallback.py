"""Join locally generated drafts to signed Debian descriptions without DDTSS."""
import hashlib
import json
import re
from pathlib import Path

from ddtp_build_debian_fallback import INDEX, descriptions
from ddtp_local_translate import REVISION, digest
from ddtp_local_workbench import collapse, parts
from ddtp_queue_correct_worker import sha


def references(root):
    refs = {}
    for path in sorted(Path(root).glob('DDTP-debian-fallback-*-utkast.json')):
        match = re.fullmatch(r'DDTP-debian-fallback-(\d+)-utkast\.json', path.name)
        if not match:
            continue
        refpath = path.with_name(f'DDTP-debian-fallback-{match[1]}-local-reference.jsonl')
        if not refpath.exists():
            continue
        drafts = {r['package']: r for r in json.loads(path.read_text())}
        for line in refpath.read_text().splitlines():
            try:
                ref = json.loads(line)
                draft = drafts.get(ref['package'])
                if (not draft or ref.get('status') != 'draft'
                        or ref.get('model_revision') != REVISION
                        or ref.get('input_sha256') != digest(
                            [draft['original_short'], *draft['original_paragraphs']])
                        or not ref.get('candidate_short') or not ref.get('candidate_paragraphs')
                        or len(ref['candidate_paragraphs']) != len(draft['original_paragraphs'])):
                    continue
                refs[(draft['description_md5'], draft['package'])] = (draft, ref)
            except (ValueError, KeyError, TypeError):
                continue
    return refs


def join(refs, records):
    for md5, package, lines in records:
        pair = refs.get((md5, package))
        if not pair or not lines or not lines[0].startswith('Description-en: '):
            continue
        draft, ref = pair
        short, long = lines[0].split(': ', 1)[1], '\n'.join(lines[1:])
        if (hashlib.md5((short+'\n'+long+'\n').encode()).hexdigest() != md5
                or short != draft['original_short']
                or parts(long) != list(map(collapse, draft['original_paragraphs']))):
            continue
        yield dict(package=package, popcon_rank=draft['popcon_rank'], description_md5=md5,
                   description_id=None, original_short=short, original_long=long,
                   source_sha256=sha(short, long), local_short=ref['candidate_short'],
                   local_paragraphs=ref['candidate_paragraphs'], live_source_checked=False,
                   language_checked=False, second_pass_checked=False)


def signed_rows(root, refs=None):
    if refs is None:
        refs = references(root)
    if not refs:
        return []
    return list(join(refs, (r for name in ('Translation-en.xz', 'Translation-contrib-en.xz')
                            for r in descriptions(INDEX / name))))
