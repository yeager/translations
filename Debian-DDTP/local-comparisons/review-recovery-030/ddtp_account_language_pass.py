"""Require a separate source comparison for each additional account."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
EVIDENCE = ROOT / 'DDTP-account-language-passes.jsonl'


def load_passes(path=EVIDENCE):
    if not path.exists():
        return {}
    result = {}
    for line in path.read_text().splitlines():
        if not line.strip():
            continue
        row = json.loads(line)
        key = tuple(row.get(k) for k in ('account', 'package', 'source_sha256', 'candidate_sha256'))
        model = (row.get('method') == 'local_model_source_comparison'
                 and row.get('model') == 'qwen3-local' and row.get('status') == 'passed'
                 and isinstance(row.get('segments'), list) and bool(row['segments'])
                 and all(s.get('index') == i and s.get('verdict') == 'equivalent'
                         and isinstance(s.get('reason'), str) and s['reason'].strip()
                         for i, s in enumerate(row['segments'])))
        if (all(key) and key[0] in ('malin', 'axel', 'alma')
                and (row.get('method') == 'assistant_separate_source_comparison' or model)
                and isinstance(row.get('compared_at'), (int, float))
                and isinstance(row.get('note'), str) and row['note'].strip()):
            if row['compared_at'] >= result.get(key, {}).get('compared_at', 0):
                result[key] = row
    return result


def account_pass(passes, account, item, candidate_hash, before=None):
    key = (account, item.get('package'), item.get('source_sha256'), candidate_hash)
    row = passes.get(key)
    if row and row.get('method') == 'local_model_source_comparison' and 'original_long' in item:
        import re
        expected = 1 + len(re.split(r'\n[ \t]*\.[ \t]*\n', item['original_long'].strip()))
        if len(row['segments']) != expected:
            return None
    if row and (before is None or row['compared_at'] <= before):
        return row
    return None
