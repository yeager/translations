#!/usr/bin/env python3
"""Verify the assembled Swedish Rails locale tree against the pinned English files."""
from pathlib import Path
import collections
import json
import re
import sys
import yaml

root = Path(__file__).resolve().parents[1]
source = root / 'upstream/config/locales'
target = root / 'integration/config/locales'
pattern = re.compile(r'%\{[^}]+\}|\{\{[^}]+\}\}|\$\{[^}]+\}|\{[\w.:-]+\}|%[-\d.]*[a-zA-Z%]')

class UniqueLoader(yaml.SafeLoader):
    pass

def unique_mapping(loader, node, deep=False):
    keys = [loader.construct_object(k, deep=deep) for k, _ in node.value]
    if len(keys) != len(set(keys)):
        raise ValueError(f'Duplicate YAML key at line {node.start_mark.line + 1}')
    return yaml.SafeLoader.construct_mapping(loader, node, deep=deep)

UniqueLoader.add_constructor(yaml.resolver.BaseResolver.DEFAULT_MAPPING_TAG, unique_mapping)

def leaves(value, path=()):
    if isinstance(value, dict):
        for key, child in value.items():
            yield from leaves(child, path + (str(key),))
    elif isinstance(value, list):
        for index, child in enumerate(value):
            yield from leaves(child, path + (str(index),))
    else:
        yield path, value

issues = []
count = 0
expected = set()
for file in sorted(source.glob('*.en.yml')) + [source / 'en.yml']:
    name = 'sv.yml' if file.name == 'en.yml' else file.name.replace('.en.', '.sv.')
    expected.add(name)
    destination = target / name
    if not destination.exists():
        issues.append([name, 'missing file'])
        continue
    a = dict(leaves(yaml.load(file.read_text(), Loader=UniqueLoader)['en']))
    b = dict(leaves(yaml.load(destination.read_text(), Loader=UniqueLoader)['sv']))
    for key in a.keys() ^ b.keys():
        issues.append([name, '.'.join(key), 'key mismatch'])
    for key in a.keys() & b.keys():
        en, sv = a[key], b[key]
        if isinstance(en, str):
            count += 1
            if not isinstance(sv, str) or not sv:
                issues.append([name, '.'.join(key), 'missing text'])
            elif collections.Counter(pattern.findall(en)) != collections.Counter(pattern.findall(sv)):
                issues.append([name, '.'.join(key), 'placeholder mismatch'])
            if isinstance(sv, str):
                tags = re.compile(r'</?[A-Za-z][A-Za-z0-9]*(?:\s[^<>]*)?\s*/?>')
                if collections.Counter(tags.findall(en)) != collections.Counter(tags.findall(sv)):
                    issues.append([name, '.'.join(key), 'markup mismatch'])
        elif type(en) != type(sv):
            issues.append([name, '.'.join(key), 'type mismatch'])
for extra in {f.name for f in target.glob('*.yml')} - expected:
    issues.append([extra, 'unexpected file'])
main = yaml.safe_load((target / 'sv.yml').read_text())['sv']
if main.get('language_name') != 'Svenska' or main.get('language_flag') != 'se':
    issues.append(['language selector metadata'])
report = {'files': len(expected), 'string_leaves': count, 'issues': issues}
(root / 'qa/integration-check.json').write_text(json.dumps(report, ensure_ascii=False, indent=2) + '\n')
print(f'{len(expected)} files, {count} strings, {len(issues)} issues')
sys.exit(bool(issues))
