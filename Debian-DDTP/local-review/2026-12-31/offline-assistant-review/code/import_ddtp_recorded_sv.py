#!/usr/bin/env python3
"""Export revision-bound recorded DDTP local reviews, without claiming publication."""
import argparse,hashlib,json,re
from pathlib import Path
import xml.etree.ElementTree as ET
from import_ddtp_sv import digest

METHODS={'local_assistant_source_comparison','local_model_separate_source_comparisons',
         'separate_source_comparison'}

def main():
 p=argparse.ArgumentParser(description=__doc__)
 p.add_argument('--workspace',type=Path,required=True)
 p.add_argument('--output',type=Path,default=Path('sv-ddtp-recorded.tmx'))
 a=p.parse_args()
 evidence=json.loads((a.workspace/'DDTP-separate-language-reviews.json').read_text())
 grouped={}
 for e in evidence:
  name=e.get('batch','')
  if (e.get('review_method') not in METHODS or not e.get('review_note')
      or not re.fullmatch(r'DDTP-archive-yeager-reviewed-\d{3,6}\.json',name)):continue
  grouped.setdefault(name,[]).append(e)
 units={};packages=set();skipped=0
 for name,entries in sorted(grouped.items()):
  batch=a.workspace/name
  try:
   raw=batch.read_bytes()
   qa=json.loads(batch.with_name(batch.stem+'-alla-granskningar.json').read_text())
   if hashlib.sha256(raw).hexdigest()!=qa['batch_sha256']:raise ValueError('stale batch')
   rows={r['package']:r for r in json.loads(raw)}
   checks={q['package']:q for q in qa['rows']}
  except (OSError,ValueError,KeyError):
   skipped+=len(entries);continue
  for e in entries:
   r=rows.get(e['package'],{});q=checks.get(e['package'],{})
   try:
    source=digest(r['original_short'],r['original_long'])
    target=digest(r['candidate_short'],r['candidate_long'])
    if not (source==r['source_sha256']==e['source_sha256']==q['source_sha256']
            and target==e['candidate_sha256']==q['candidate_sha256']
            and q['all_five_reports_current'] and not q['lint_errors']):
     raise ValueError('unmatched evidence')
   except (ValueError,KeyError):
    skipped+=1;continue
   packages.add(e['package'])
   for field in ('short','long'):
    pair=r['original_'+field],r['candidate_'+field]
    if all(t.strip() for t in pair):
     methods,names=units.setdefault(pair,(set(),set()))
     methods.add(e['review_method']);names.add(e['package'])
 root=ET.Element('tmx',version='1.4')
 ET.SubElement(root,'header',creationtool='import_ddtp_recorded_sv.py',creationtoolversion='1',
               segtype='block',adminlang='en',srclang='en',datatype='PlainText')
 body=ET.SubElement(root,'body')
 for (en,sv),(methods,names) in sorted(units.items()):
  tu=ET.SubElement(body,'tu',tuid=digest(en,sv))
  ET.SubElement(tu,'prop',type='x-ddtp-package').text=', '.join(sorted(names))
  ET.SubElement(tu,'prop',type='x-review-status').text='; '.join(sorted(methods))+'; publication-not-asserted'
  for lang,text in [('en',en),('sv',sv)]:
   tuv=ET.SubElement(tu,'tuv',{'{http://www.w3.org/XML/1998/namespace}lang':lang})
   ET.SubElement(tuv,'seg').text=text
 ET.indent(root,space='  ')
 ET.ElementTree(root).write(a.output,encoding='utf-8',xml_declaration=True)
 print(json.dumps(dict(packages=len(packages),translation_units=len(units),skipped_evidence=skipped)))
if __name__=='__main__':main()
