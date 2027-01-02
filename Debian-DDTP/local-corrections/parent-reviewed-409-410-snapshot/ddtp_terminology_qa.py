#!/usr/bin/env python3
"""Read-only DDTP suggestions from Swedish FOSS termbank and TMX memories.

Matches are review prompts, never automatic corrections or approvals.
"""

import argparse
import csv
import fcntl
import hashlib
import io
import json
import re
import subprocess
import time
import xml.etree.ElementTree as ET
from collections import defaultdict
from contextlib import nullcontext
from pathlib import Path

TERM_ROOT = Path('/usr/share/swedish-foss-terminology')
TM_ROOT = Path('/usr/share/swedish-tm')
DDTP_TM_ROOT = Path.home() / '.local/share/ddtp-swedish-tm-sync'
TM_FILES = ('sv-ubuntu.tmx', 'sv-gnome.tmx', 'sv-kde.tmx', 'sv-tp.tmx')


def norm(text):
    return ' '.join(text.casefold().split())


def words(text):
    return re.findall(r"[\w.+-]+", text.casefold())


def key(text):
    return ' '.join(words(text))


def phrases(text, max_words=5):
    tokens = words(text)
    return {' '.join(tokens[i:i+n]) for n in range(2, max_words+1)
            for i in range(len(tokens)-n+1)}


def load_terms(path, source_texts):
    wanted = set().union(*(phrases(text) for text in source_texts))
    result = defaultdict(list)
    with path.open(encoding='utf-8', newline='') as f:
        for row in csv.DictReader(f):
            source = key(row['source'])
            if source not in wanted: continue
            try: confidence = float(row['confidence'])
            except ValueError: continue
            if confidence < .95: continue
            result[source].append({'source': row['source'], 'canonical': row['canonical'],
                                   'confidence': confidence,
                                   'source_file': str(path)})
    return result


def read_ddtp_snapshot(path, lock_path=None):
    """Read a complete TMX revision while the DDTP synchronizer may be updating it."""
    for attempt in range(3):
        try:
            with (lock_path.open('a') if lock_path else nullcontext()) as lock:
                if lock:
                    fcntl.flock(lock, fcntl.LOCK_SH)
                data = path.read_bytes()
            root = ET.fromstring(data)
            if root.tag != 'tmx' or root.find('body') is None:
                raise ValueError('Invalid DDTP TMX')
            return data
        except (OSError, ET.ParseError, ValueError):
            if attempt == 2:
                raise
            time.sleep(0.5 * (attempt + 1))


def load_tm(files, source_texts, snapshots=None):
    snapshots = snapshots or {}
    wanted = set().union(*(phrases(text) for text in source_texts))
    found = defaultdict(list)
    for path in files:
        if path not in snapshots and not path.exists(): continue
        source = io.BytesIO(snapshots[path]) if path in snapshots else path
        for _, element in ET.iterparse(source, events=('end',)):
            if element.tag != 'tu': continue
            translations = {}
            for tuv in element.findall('tuv'):
                lang = tuv.get('{http://www.w3.org/XML/1998/namespace}lang') or tuv.get('lang')
                seg = tuv.find('seg')
                if lang in ('en', 'sv') and seg is not None:
                    translations[lang] = ''.join(seg.itertext()).strip()
            en, sv = translations.get('en'), translations.get('sv')
            if en and sv and key(en) in wanted:
                found[key(en)].append({'english': en, 'swedish': sv,
                                        'source_file': str(path)})
            element.clear()
    return found


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('batches', type=Path, nargs='+')
    ap.add_argument('--output', type=Path, required=True)
    ap.add_argument('--term-csv', type=Path, default=TERM_ROOT / 'termbank-flat.csv')
    ap.add_argument('--tm-root', type=Path, default=TM_ROOT)
    ap.add_argument('--ddtp-tm-root', type=Path, default=DDTP_TM_ROOT,
                    help='Checkout containing the signed, reviewed DDTP memory')
    args = ap.parse_args()
    entries = [(p.name, x) for p in args.batches for x in json.loads(p.read_text(encoding='utf-8'))]
    source_texts = [x['original_short'] + '\n' + x['original_long'] for _, x in entries]
    terms = load_terms(args.term_csv, source_texts)
    tm_files = [args.tm_root / name for name in TM_FILES]
    # Only use the signed reviewed corpus here. Recorded and draft memories
    # have different evidence levels and must not become canonical suggestions.
    ddtp_memory = args.ddtp_tm_root / 'sv-ddtp.tmx'
    if ddtp_memory.exists():
        tm_files.append(ddtp_memory)
    snapshots = {}
    if ddtp_memory in tm_files:
        lock_path = (DDTP_TM_ROOT.parent / '.ddtp-swedish-tm-sync.lock'
                     if args.ddtp_tm_root.resolve() == DDTP_TM_ROOT.resolve() else None)
        snapshots[ddtp_memory] = read_ddtp_snapshot(ddtp_memory, lock_path)
    memories = load_tm(tm_files, source_texts, snapshots)
    rows = []
    for batch, entry in entries:
        english = entry['original_short'] + '\n' + entry['original_long']
        swedish = entry['candidate_short'] + '\n' + entry['candidate_long']
        variants = phrases(english)
        term_flags = []
        tm_suggestions = []
        for phrase in sorted(variants, key=lambda x: (-len(x), x)):
            for term in terms.get(phrase, []):
                if norm(term['canonical']) not in norm(swedish):
                    term_flags.append(term)
            for memory in memories.get(phrase, []):
                if norm(memory['swedish']) not in norm(swedish):
                    tm_suggestions.append(memory)
        rows.append({'batch': batch, 'package': entry['package'],
                     'description_id': entry.get('description_id'),
                     'source_sha256': entry.get('source_sha256'),
                     'candidate_sha256': hashlib.sha256(
                         (entry['candidate_short'] + '\n' + entry['candidate_long']).encode('utf-8')
                     ).hexdigest(),
                     'term_suggestions': term_flags[:20],
                     'tm_suggestions': tm_suggestions[:10],
                     'status': 'manual_review_only'})
    args.output.write_text(''.join(json.dumps(row, ensure_ascii=False) + '\n' for row in rows),
                           encoding='utf-8')
    def file_digest(path):
        if path in snapshots:
            return hashlib.sha256(snapshots[path]).hexdigest()
        h = hashlib.sha256()
        with path.open('rb') as f:
            for block in iter(lambda: f.read(1024 * 1024), b''): h.update(block)
        return h.hexdigest()
    versions = {}
    for package in ('swedish-foss-terminology', 'swedish-tm'):
        result = subprocess.run(['dpkg-query', '-W', '-f=${Version}', package],
                                capture_output=True, text=True, check=False)
        versions[package] = result.stdout.strip() if result.returncode == 0 else None
    manifest = {'status': 'review_suggestions_only', 'packages': len(rows),
                'repositories': ['https://github.com/yeager/swedish-foss-terminology',
                                 'https://github.com/yeager/swedish-tm'],
                'installed_versions': versions,
                'resources': [{'file': str(path), 'sha256': file_digest(path)}
                              for path in [args.term_csv, *tm_files] if path in snapshots or path.exists()]}
    args.output.with_suffix('.sources.json').write_text(
        json.dumps(manifest, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    print(f'{len(rows)} packages; {sum(bool(r["term_suggestions"]) for r in rows)} with term suggestions; '
          f'{sum(bool(r["tm_suggestions"]) for r in rows)} with TM suggestions')


if __name__ == '__main__': main()
