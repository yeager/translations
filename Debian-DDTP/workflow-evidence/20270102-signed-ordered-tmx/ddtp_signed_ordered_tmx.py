#!/usr/bin/env python3
"""Export only signed Swedish text with an exact documented ordered review chain."""
import hashlib
import json
import xml.etree.ElementTree as ET
from pathlib import Path
from ddtp_queue_correct_worker import sha, candidate_sha

ROOT = Path(__file__).resolve().parent

def collect(completion, publication, pairs, saved, release):
    from ddtp_verify_signed_publications import text_key
    if (completion.get('release_sha256') != release
            or publication.get('release_sha256') != release):
        raise ValueError('Signed evidence belongs to a different release')
    exact = {(r['package'], r['source_sha256'], r['candidate_sha256']): r
             for r in publication['rows'] if r.get('status') == 'signed_exact'}
    units = {}
    for entry in completion['complete']:
        key = tuple(entry.get(k) for k in ('package', 'source_sha256', 'candidate_sha256'))
        record = exact.get(key)
        if not record:
            raise ValueError('Ordered review lacks exact signed publication')
        reviewed = saved.get(key)
        if (not reviewed or sha(reviewed['original_short'], reviewed['original_long']) != key[1]
                or candidate_sha(reviewed) != key[2]):
            raise ValueError('Missing exact reviewed text: ' + key[0])
        matched = False
        for md5 in record['description_md5']:
            row = pairs.get(md5)
            if not row:
                continue
            if (text_key(row['original_short'], row['original_long'])
                    != text_key(reviewed['original_short'], reviewed['original_long'])
                    or text_key(row['candidate_short'], row['candidate_long'])
                    != text_key(reviewed['candidate_short'], reviewed['candidate_long'])):
                continue
            matched = True
            for field in ('short', 'long'):
                pair = row['original_' + field], row['candidate_' + field]
                if all(t.strip() for t in pair):
                    units.setdefault(pair, set()).add(key[0])
            break
        if not matched:
            raise ValueError('Signed text does not match ordered review: ' + key[0])
    return units

def export(output, root=ROOT):
    from ddtp_build_debian_fallback import INDEX
    from ddtp_signed_published_sources import signed_pairs
    release = hashlib.sha256((INDEX / 'InRelease').read_bytes()).hexdigest()
    completion = json.loads((root / 'DDTP-verified-completion.json').read_text())
    publication = json.loads((root / 'DDTP-signed-exact-publication.json').read_text())
    from ddtp_verify_signed_publications import saved_rows
    saved = saved_rows(root, include_observed=True)
    units = collect(completion, publication, signed_pairs(), saved, release)
    if not units:
        raise ValueError('No signed ordered-review units')
    doc = ET.Element('tmx', version='1.4')
    ET.SubElement(doc, 'header', creationtool='ddtp_signed_ordered_tmx',
                  creationtoolversion='1', segtype='block', adminlang='en',
                  srclang='en', datatype='PlainText')
    body = ET.SubElement(doc, 'body')
    for (en, sv), names in sorted(units.items()):
        uid = hashlib.sha256((en + '\n' + sv).encode()).hexdigest()
        tu = ET.SubElement(body, 'tu', tuid=uid)
        ET.SubElement(tu, 'prop', type='x-ddtp-package').text = ', '.join(sorted(names))
        ET.SubElement(tu, 'prop', type='x-review-status').text = 'signed archive; ordered account chain; whitespace-normalized text match'
        ET.SubElement(tu, 'prop', type='x-debian-release-sha256').text = release
        for lang, text in [('en', en), ('sv', sv)]:
            ET.SubElement(ET.SubElement(tu, 'tuv', {'{http://www.w3.org/XML/1998/namespace}lang': lang}), 'seg').text = text
    ET.ElementTree(doc).write(output, encoding='utf-8', xml_declaration=True)
    return len(units)
