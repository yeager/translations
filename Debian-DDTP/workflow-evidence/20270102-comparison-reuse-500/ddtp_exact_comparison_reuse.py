"""Reuse advisory model evidence only for identical source and Swedish text."""
import hashlib
import json
import re

from ddtp_queue_correct_worker import candidate_sha, sha

TEXT_FIELDS = ('original_short', 'original_long', 'candidate_short', 'candidate_long')


def prose_identity(item):
    """Allow line wrapping only in ordinary prose, retaining paragraph boundaries."""
    from ddtp_structure_gate import source_list_markers
    fields = []
    for field in TEXT_FIELDS:
        text = item.get(field)
        if not isinstance(text, str) or any(c in text for c in ('\t', '`')):
            return None
        if source_list_markers(text) or re.search(r'(?m)^  +\S', text):
            return None
        paragraphs = re.split(r'\n[ ]*\.[ ]*\n', text.strip())
        fields.append(tuple(' '.join(p.split()) for p in paragraphs))
    return tuple(fields)


def prose_comparison_index(exact_index):
    index = {}
    for records in exact_index.values():
        for record in records:
            identity = prose_identity(record['item'])
            if identity is not None:
                index.setdefault(identity, []).append(record)
    return index


def reuse_wrapped_comparison(item, index, origin):
    """Reuse only when every English and Swedish word and paragraph matches."""
    identity = prose_identity(item)
    if identity is None or sha(item['original_short'], item['original_long']) != item['source_sha256']:
        return None
    for original in index.get(identity, ()):
        old = original['item']
        if all(old[k] == item[k] for k in TEXT_FIELDS):
            continue
        digest = hashlib.sha256(json.dumps(original, sort_keys=True,
                                            ensure_ascii=False).encode()).hexdigest()
        reused = dict(original, package=item['package'], item=item, origin=origin,
                    source_sha256=item['source_sha256'], candidate_sha256=candidate_sha(item),
                    reused_from=dict(package=old['package'], evidence_sha256=digest,
                                     compared_at=original['compared_at'],
                                     equivalence='prose_line_wrapping_only'),
                    independent_account_review=False)
        from ddtp_workbench_semantic_stage import comparison_metadata
        if comparison_metadata(reused)['second_pass_checked']:
            return reused
    return None


def exact_comparison_index(paths):
    """Index complete two-pass model evidence, retaining its original identity."""
    from ddtp_workbench_semantic_stage import comparison_metadata, complete_records
    result = {}
    for path in paths:
        if not path.exists():
            continue
        rows = (json.loads(path.read_text()) if path.suffix == '.json'
                else complete_records(path))
        for entry in rows:
            item = entry.get('item') or {}
            try:
                key = (entry['source_sha256'], entry['candidate_sha256'])
                if (entry.get('status') != 'compared'
                    or entry.get('protocol') != 'yeager-malin-source-v1'
                    or entry.get('model') != 'qwen3-local'
                    or not isinstance(entry.get('compared_at'), (int, float))
                    or item.get('package') != entry.get('package')
                    or sha(item['original_short'], item['original_long']) != key[0]
                    or candidate_sha(item) != key[1]
                    or not comparison_metadata(entry)['second_pass_checked']):
                    continue
                result.setdefault(key, []).append(entry)
            except (KeyError, TypeError, ValueError):
                continue
    return result


def reuse_exact_comparison(item, index, origin):
    """Return attributed advisory evidence, or None for any text difference."""
    key = (item['source_sha256'], candidate_sha(item))
    if sha(item['original_short'], item['original_long']) != key[0]:
        return None
    for original in index.get(key, ()):
        if not all(original['item'].get(k) == item.get(k) for k in TEXT_FIELDS):
            continue
        digest = hashlib.sha256(json.dumps(original, sort_keys=True,
                                            ensure_ascii=False).encode()).hexdigest()
        return dict(original, package=item['package'], item=item, origin=origin,
                    reused_from=dict(package=original['package'], evidence_sha256=digest,
                                     compared_at=original['compared_at']),
                    independent_account_review=False)
    return None
