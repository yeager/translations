"""Compare the Babblebird snapshot with the actual Luft and Roof PR heads."""
from pathlib import Path
from collections import Counter
import csv, json, subprocess
from fluent.syntax import FluentParser, FluentSerializer, ast

root = Path(__file__).resolve().parent
parser, serializer = FluentParser(), FluentSerializer()
repos = {
    'Luft': ('/tmp/luft-source', 'refs/remotes/origin/babblebird-pr-22'),
    'Roof': ('/tmp/luft-roof', 'refs/remotes/origin/babblebird-pr-1'),
}

def git(repo, *args):
    return subprocess.run(['git', '-C', repo, *args], capture_output=True, text=True)

def entries(text):
    out = {}
    for item in parser.parse(text).body:
        if isinstance(item, ast.Message):
            item.comment = None
            out[item.id.name] = serializer.serialize_entry(item).strip()
    return out

cache = {}
def catalog(name, path):
    key = name, path
    if key not in cache:
        repo, ref = repos[name]
        result = git(repo, 'show', ref + ':' + path)
        cache[key] = None if result.returncode else entries(result.stdout)
    return cache[key]

snapshot = json.loads(Path('/tmp/luft-babblebird-live.json').read_text())
out = root / 'qa/delivery'
out.mkdir(parents=True, exist_ok=True)
counts = Counter()
with (out / 'messages.tsv').open('w', newline='') as f:
    writer = csv.writer(f, delimiter='\t', lineterminator='\n')
    writer.writerow(['repository', 'area', 'file', 'key', 'babblebird_state', 'source_at_pr', 'translation_at_pr'])
    for area, rows in snapshot.items():
        for row in rows:
            name = 'Roof' if row['file'].startswith('locales/') else 'Luft'
            enpath = row['file'].replace('{lang}', 'en')
            svpath = row['file'].replace('{lang}', 'sv')
            en, sv = catalog(name, enpath), catalog(name, svpath)
            key, tr = row['key'], row['translation']
            source = entries(key + ' ' + row['body']).get(key)
            source_status = 'same' if en and en.get(key) == source else 'different_or_missing'
            if sv is None:
                status = 'file_missing'
            elif key not in sv:
                status = 'key_missing'
            elif not tr:
                status = 'pr_has_translation_babblebird_empty'
            else:
                target = entries(key + ' ' + tr['body']).get(key)
                status = 'same' if sv[key] == target else 'different'
            counts[name, source_status, status] += 1
            writer.writerow([name, area, svpath, key, tr['state'] if tr else 'missing', source_status, status])
summary = {
    'heads': {name: git(repo, 'rev-parse', ref).stdout.strip() for name, (repo, ref) in repos.items()},
    'counts': [{'repository': n, 'source': s, 'translation': t, 'count': v}
               for (n, s, t), v in sorted(counts.items())],
    'note': 'Compares the snapshot with the named open PR heads, not the merged default branch or deployed website.',
}
(out / 'summary.json').write_text(json.dumps(summary, indent=2) + '\n')
print(json.dumps(summary, indent=2))
