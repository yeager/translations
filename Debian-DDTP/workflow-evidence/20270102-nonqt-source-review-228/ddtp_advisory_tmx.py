#!/usr/bin/env python3
"""Export hash-checked local advisory comparisons as a separately labeled TMX."""
import argparse
import hashlib
import json
import re
import xml.etree.ElementTree as ET
from pathlib import Path


def digest(short, long):
    return hashlib.sha256((short+'\n'+long).encode()).hexdigest()


def export(root, output):
    latest = {}
    for path in sorted(root.glob('DDTP-advisory-source-review-*.json')):
        if not re.fullmatch(r'DDTP-advisory-source-review-\d{3}\.json',path.name):
            continue
        raw = path.read_bytes()
        report = json.loads(path.with_name(path.stem+'-alla-granskningar.json').read_text())
        if report['batch_sha256'] != hashlib.sha256(raw).hexdigest():
            raise ValueError('Batch hash mismatch: '+path.name)
        checks = {q['package']:q for q in report['rows']}
        for row in json.loads(raw):
            name = row['package']
            source = digest(row['original_short'],row['original_long'])
            candidate = digest(row['candidate_short'],row['candidate_long'])
            q = checks[name]
            if (not row.get('advisory_only') or not row.get('language_checked')
                or source != row['source_sha256'] or q['source_sha256'] != source
                or q['candidate_sha256'] != candidate
                or not q['all_five_reports_current'] or q['lint_errors']):
                raise ValueError('Unverified advisory row: '+name)
            latest[(name,source)] = row
    units = {}
    for (name,_),row in latest.items():
        for field in ('short','long'):
            pair = row['original_'+field],row['candidate_'+field]
            if all(t.strip() for t in pair):
                units.setdefault(pair,set()).add(name)
    if not units:
        raise ValueError('No verified advisory units')
    doc = ET.Element('tmx',version='1.4')
    ET.SubElement(doc,'header',creationtool='ddtp_advisory_tmx',creationtoolversion='1',
                  segtype='block',adminlang='en',srclang='en',datatype='PlainText')
    body = ET.SubElement(doc,'body')
    for (en,sv),names in sorted(units.items()):
        tu = ET.SubElement(body,'tu',tuid=digest(en,sv))
        ET.SubElement(tu,'prop',type='x-ddtp-package').text = ', '.join(sorted(names))
        ET.SubElement(tu,'prop',type='x-review-status').text = (
            'Local source comparison and automated QA; not independently approved or published')
        for lang,text in [('en',en),('sv',sv)]:
            ET.SubElement(ET.SubElement(tu,'tuv',{'{http://www.w3.org/XML/1998/namespace}lang':lang}),'seg').text=text
    ET.indent(doc,space='  ')
    ET.ElementTree(doc).write(output,encoding='utf-8',xml_declaration=True)
    ET.parse(output)
    return len(units)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root',type=Path,default=Path(__file__).resolve().parent)
    parser.add_argument('--output',type=Path,required=True)
    args = parser.parse_args()
    print('Advisory units',export(args.root,args.output))
