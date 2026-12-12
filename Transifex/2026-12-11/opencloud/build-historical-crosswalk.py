import collections
import json
import pathlib
import re
import xml.etree.ElementTree as ET
import gzip
import polib

ARCHIVE = pathlib.Path('/home/yeager/Dokument/ChatGPT/l10n/work-gnome-20261202/publish-translations/OpenCloud')
HERE = pathlib.Path(__file__).parent
LIVE = json.load(gzip.open(HERE / 'live-rows.json.gz', 'rt', encoding='utf-8'))
old = collections.defaultdict(lambda: collections.defaultdict(list))

def add(resource, key, target, file):
    if key and target is not None:
        v = {'target': target, 'file': file.name}
        if v not in old[resource][key]:
            old[resource][key].append(v)

# gettext catalogs, keeping only non-fuzzy, active translations.
for file in ARCHIVE.glob('*.po'):
    if 'reviewed' not in file.name and 'review-pass' not in file.name and file.name not in {'web-app-store-sv.po', 'web-ocm-sv.po', 'web-text-editor-sv.po'}:
        continue
    stem = file.stem
    prefix = ''
    if stem.startswith('opencloud-'):
        raw = stem[len('opencloud-'):]
        if raw == 'android' or raw == 'desktop' or raw.startswith('web-'):
            stem = raw
        else:
            prefix = 'opencloud-'
            stem = raw
    stem = re.sub(r'-sv-(?:reviewed|review-pass\d*)-2026\d{4}$', '', stem)
    stem = prefix + stem
    stem = re.sub(r'\.sv$', '', stem)
    try:
        po = polib.pofile(str(file))
    except Exception:
        continue
    for entry in po:
        if entry.obsolete or entry.fuzzy or not entry.msgid:
            continue
        if entry.msgid_plural:
            for index, target in entry.msgstr_plural.items():
                source = entry.msgid if int(index) == 0 else entry.msgid_plural
                add(stem, source, target, file)
        elif entry.msgstr:
            add(stem, entry.msgid, entry.msgstr, file)

# Qt desktop catalog.
for file in ARCHIVE.glob('*.ts'):
    try:
        root = ET.parse(file).getroot()
    except Exception:
        continue
    for message in root.findall('.//message'):
        source = message.findtext('source') or ''
        translation = message.find('translation')
        if translation is not None and translation.get('type') != 'unfinished':
            add('desktop', source, ''.join(translation.itertext()), file)

# Android XML uses stable resource names as Transifex keys.
for file in ARCHIVE.glob('*android*.xml'):
    try:
        root = ET.parse(file).getroot()
    except Exception:
        continue
    for element in root:
        if element.tag == 'string' and element.get('name'):
            add('android', '@key:' + element.get('name'), ''.join(element.itertext()), file)

# iOS string catalogs; resource-specific mappings follow the archived filenames.
ios_files = {
    'ios-sv-reviewed-20261011.xcstrings': 'ios',
    'ios-action-extension-sv-reviewed-20261011.xcstrings': 'ios-action-extension',
    'ios-file-provider-sv-reviewed-20261011.xcstrings': 'ios-file-provider',
    'ios-framework-sv-reviewed-20261011.xcstrings': 'ios-framework',
    'ios-sdk-sv-review-pass-20261011.xcstrings': 'ios-sdk',
    'ios-sdk-ui-sv-reviewed-20261011.xcstrings': 'ios-sdk-ui',
    'ios-share-extension-sv-reviewed-20261011.xcstrings': 'ios-share-extension',
}
for filename, resource in ios_files.items():
    file = ARCHIVE / filename
    if not file.exists():
        continue
    data = json.loads(file.read_text(encoding='utf-8'))
    for key, value in data.get('strings', {}).items():
        source = (value.get('localizations', {}).get('en', {}).get('stringUnit') or {}).get('value', key)
        target = (value.get('localizations', {}).get('sv', {}).get('stringUnit') or {}).get('value')
        add(resource, source, target, file)

# iOS Intents .strings keys are the stable Transifex keys for that resource.
file = ARCHIVE / 'ios-intents-sv-reviewed-20261011.strings'
if file.exists():
    pattern = re.compile(r'"((?:\\.|[^"\\])*)"\s*=\s*"((?:\\.|[^"\\])*)"\s*;')
    for key, target in pattern.findall(file.read_text(encoding='utf-8')):
        def unescape(value):
            return re.sub(r'\\([\\"\n])', lambda m: {'n': '\n'}.get(m.group(1), m.group(1)), value)
        add('ios-intents', '@key:' + unescape(key), unescape(target), file)

exact = []
changed = []
not_in_archive = []
plural_needs_form_check = []
by_resource = collections.Counter()
for row in LIVE:
    resource = row['resource']
    source = row.get('source_forms', {}).get('other', row.get('source', ''))
    target = row.get('target_forms', {}).get('other', row.get('target', ''))
    if row.get('pluralized'):
        plural_needs_form_check.append(row['translation_id'])
        continue
    lookup = '@key:' + row['key'] if resource in {'android', 'ios-intents'} else source
    candidates = old[resource].get(lookup)
    if not candidates:
        not_in_archive.append(row['translation_id'])
        continue
    matches = [x for x in candidates if x['target'] == target]
    result = {
        'translation_id': row['translation_id'], 'resource': resource, 'key': row['key'],
        'source': source, 'current_target': target,
        'historical_targets': sorted({x['target'] for x in candidates}),
        'historical_files': sorted({x['file'] for x in candidates}),
    }
    if matches:
        exact.append(result)
        by_resource[resource] += 1
    else:
        changed.append(result)

output = {
    'created': '2026-12-12',
    'source_archive': 'yeager/translations work-gnome-20261202/publish-translations/OpenCloud reviewed catalogs',
    'purpose': "Deduplicate current OpenCloud rows against the user's earlier reviewed Transifex backup. Exact source/key and Swedish-target matches are treated as previously reviewed; changed targets remain eligible for a fresh review.",
    'current_live_rows': len(LIVE),
    'historical_exact_target_matches': len(exact),
    'historical_source_matches_with_changed_target': len(changed),
    'not_found_in_historical_review': len(not_in_archive),
    'plural_rows_excluded_until_both_forms_are_verified': len(plural_needs_form_check),
    'exact_matches_by_resource': dict(sorted(by_resource.items())),
    'exact_matches': exact,
    'changed_targets': changed,
    'not_found_translation_ids': not_in_archive,
    'plural_needs_form_check_translation_ids': plural_needs_form_check,
}
(HERE / 'historical-reviewed-crosswalk-20261212.json').write_text(json.dumps(output, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
print(json.dumps({k: output[k] for k in ('current_live_rows','historical_exact_target_matches','historical_source_matches_with_changed_target','not_found_in_historical_review','plural_rows_excluded_until_both_forms_are_verified','exact_matches_by_resource')}, ensure_ascii=False, indent=2))
