"""Reuse unverified local Popcon drafts only against exact signed Debian sources."""
import csv
import hashlib
import json
from pathlib import Path
from ddtp_build_debian_fallback import INDEX, descriptions
from ddtp_local_workbench import parts, collapse
from ddtp_queue_correct_worker import sha
from ddtp_content_scope import requires_scope_review
from ddtp_local_translate import RISK
from ddtp_structure_gate import source_list_markers
from ddtp_source_identity import source_identity


def join(draft, source, rank):
    """Return an unreviewed candidate only if the complete English source matches."""
    md5, package, lines = source
    if (draft.get('package') != package or draft.get('description_md5') != md5
        or not lines or not lines[0].startswith('Description-en: ')):
        return None
    short = lines[0].split(': ',1)[1]
    long = '\n'.join(lines[1:])
    if (hashlib.md5((short+'\n'+long+'\n').encode()).hexdigest() != md5
        or short != draft.get('original_short')
        or parts(long) != list(map(collapse,draft.get('original_paragraphs',[])))):
        return None
    target = draft.get('candidate_paragraphs')
    target_short = draft.get('candidate_short')
    if (not target_short or not target or len(target) != len(parts(long))
        or requires_scope_review(short,long) or RISK.search(short+' '+long)
        or source_list_markers(long)):
        return None
    return dict(package=package,description_md5=md5,description_id=None,
                popcon_rank=rank,original_short=short,original_long=long,
                source_sha256=sha(short,long),local_short=target_short,
                local_paragraphs=target,ubuntu_sources=draft.get('ubuntu_sources',[]),
                live_source_checked=False,language_checked=False,
                second_pass_checked=False,provenance='unreviewed historical Popcon draft')


def candidates(root, used, signed_sv, limit=500):
    root=Path(root)
    with (root/'.ddtp-current-popcon.tsv').open() as stream:
        ranks={(r['paket'],r['beskrivnings_md5']):int(r['popcon_rank'])
               for r in csv.DictReader(stream,delimiter='\t')}
    sources={}
    for filename in ('Translation-en.xz','Translation-contrib-en.xz'):
        for md5,name,lines in descriptions(INDEX/filename):
            if (name,md5) in ranks and md5 not in signed_sv:
                sources[(name,md5)]=(md5,name,lines)
    found={}
    for path in sorted(root.glob('DDTP-popcon-batch-*-utkast.json')):
        for draft in json.loads(path.read_text()):
            key=(draft.get('package'),draft.get('description_md5'))
            if key not in sources or key in found:
                continue
            row=join(draft,sources[key],ranks[key])
            if (row and (row['package'],row['source_sha256']) not in used
                and (row['package'],source_identity(row)) not in used):
                found[key]=row
    selected=[]
    names=set()
    for row in sorted(found.values(),key=lambda r:(r['popcon_rank'],r['package'])):
        if row['package'] in names:
            continue
        selected.append(row);names.add(row['package'])
        if len(selected)>=limit:break
    return selected
