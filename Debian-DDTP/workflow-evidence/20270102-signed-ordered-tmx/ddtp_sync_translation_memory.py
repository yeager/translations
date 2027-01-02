#!/usr/bin/env python3
"""Publish recorded DDTP memory and separately labelled offline comparisons."""
import fcntl, hashlib, json, os, shutil, sqlite3, subprocess, sys, tempfile
import xml.etree.ElementTree as ET
from pathlib import Path
from ddtp_workbench_semantic_stage import comparison_metadata
from ddtp_manual_signed_tmx import export as manual_signed_export
from ddtp_live_reviewed_tmx import export as live_reviewed_export
from ddtp_live_source_checked_tmx import export as live_source_export
from ddtp_advisory_tmx import export as advisory_export
from ddtp_local_comparison_tmx import export as local_comparison_export, exclude_rejected_agent_units

ROOT=Path(__file__).resolve().parent
REPO=Path.home()/'.local/share/ddtp-swedish-tm-sync'
DB=ROOT/'.ddtp-offline-review/queue.sqlite3'

def digest(a,b):
 return hashlib.sha256((a+'\n'+b).encode()).hexdigest()

def independently_compared_units(root):
 """Yield only exact, QA-bound local comparisons. These are not approvals."""
 from ddtp_semantic_hold import semantic_hold
 from ddtp_queue_correct_worker import candidate_sha, sha
 folder = root / '.ddtp-offline-review'
 tools = {'svlang', 'hunspell-sv', 'swedish-tm', 'l10n-lint', 'swedish-foss-terminology'}
 for report_path in sorted(root.glob('DDTP-nonqt-independent-review-*.json')):
  try:
   report = json.loads(report_path.read_text())
   name = report['batch']
   if (Path(name).name != name or not name.startswith('batch-')
       or not name.endswith('.json') or report.get('signed_source_verified') is not True):
    continue
   batch = folder / name
   qa_path = folder / (batch.stem + '-alla-granskningar.json')
   raw = batch.read_bytes()
   qa_raw = qa_path.read_bytes()
   qa = json.loads(qa_raw)
   if (hashlib.sha256(raw).hexdigest() != report['batch_sha256']
       or hashlib.sha256(qa_raw).hexdigest() != report['qa_sha256']
       or qa.get('batch_sha256') != report['batch_sha256']):
    continue
   rows = {(r['package'], r['source_sha256'], candidate_sha(r)): r for r in json.loads(raw)}
   checks = {(r['package'], r['source_sha256'], r['candidate_sha256']): r for r in qa['rows']}
   for finding in report['rows']:
    key = (finding['package'], finding['source_sha256'], finding['candidate_sha256'])
    row, check = rows.get(key), checks.get(key)
    if (finding.get('finding') != 'semantically_equivalent' or not finding.get('note')
        or not row or not check or semantic_hold(row)
        or sha(row['original_short'], row['original_long']) != key[1]
        or not check.get('all_five_reports_current') or check.get('lint_errors')
        or not all(check.get('tools_current', {}).get(t) is True for t in tools)):
     continue
    for field in ('short', 'long'):
     en, sv = row['original_'+field], row['candidate_'+field]
     if en.strip() and sv.strip():
      yield key[0], en, sv
  except (OSError, ValueError, KeyError, TypeError):
   continue

def offline_export(output):
 checks=set()
 for path in (ROOT/'.ddtp-offline-review').glob('*-alla-granskningar.json'):
  try:
   batch=path.with_name(path.name.replace('-alla-granskningar.json','.json'))
   report=json.loads(path.read_text())
   if hashlib.sha256(batch.read_bytes()).hexdigest()!=report['batch_sha256']:continue
   checks.update((r['package'],r['source_sha256'],r['candidate_sha256'])
     for r in report['rows'] if r['all_five_reports_current'] and not r['lint_errors'])
  except (OSError,ValueError,KeyError):continue
 db=sqlite3.connect(DB.as_uri()+'?mode=ro',uri=True)
 units={}
 for name,source,candidate,raw,evidence in db.execute(
  "select package,source,candidate,item,evidence from jobs where status in ('assistant_compared','local_compared','staged')"):
  try:
   r=json.loads(raw); e=json.loads(evidence)
   if ((name,source,candidate) not in checks
       or digest(r['original_short'],r['original_long'])!=source
       or digest(r['candidate_short'],r['candidate_long'])!=candidate
       or not e.get('compared_at')):continue
   manual=(e.get('status')=='local_assistant_compared' and bool(e.get('manual_note'))
           and e.get('source_sha256')==source and e.get('candidate_sha256')==candidate)
   model=(e.get('status')=='compared' and e.get('source_sha256')==source
          and e.get('candidate_sha256')==candidate and comparison_metadata(e)['second_pass_checked'])
   if not (manual or model):continue
   for field in ('short','long'):
    pair=r['original_'+field],r['candidate_'+field]
    if all(t.strip() for t in pair):
     units.setdefault(pair,set()).add(name)
  except (ValueError,KeyError,TypeError):continue
 db.close()
 for name,en,sv in independently_compared_units(ROOT):
  units.setdefault((en,sv),set()).add(name)
 root=ET.Element('tmx',version='1.4')
 ET.SubElement(root,'header',creationtool='ddtp_sync_translation_memory',creationtoolversion='1',
  segtype='block',adminlang='en',srclang='en',datatype='PlainText')
 body=ET.SubElement(root,'body')
 for (en,sv),names in sorted(units.items()):
  tu=ET.SubElement(body,'tu',tuid=digest(en,sv))
  ET.SubElement(tu,'prop',type='x-ddtp-package').text=', '.join(sorted(names))
  ET.SubElement(tu,'prop',type='x-review-status').text='local comparison; publication-not-asserted'
  for lang,text in [('en',en),('sv',sv)]:
   ET.SubElement(ET.SubElement(tu,'tuv',{'{http://www.w3.org/XML/1998/namespace}lang':lang}),'seg').text=text
 ET.indent(root,space='  ')
 ET.ElementTree(root).write(output,encoding='utf-8',xml_declaration=True)
 return len(units)

def git(*args):
 return subprocess.run(['git',*args],cwd=REPO,check=True,stdout=subprocess.PIPE,text=True,timeout=180).stdout

def signed_export(output):
 status=json.loads((ROOT/'DDTP-signed-qa-status.json').read_text())
 release=status['release_sha256']
 if len(release)!=64 or any(c not in '0123456789abcdef' for c in release):
  raise ValueError('Invalid signed release hash')
 qa=ROOT/'.ddtp-signed-qa'/release
 if not qa.is_dir() or not (ROOT/'DDTP-signed-semantic-checks.jsonl').is_file():
  raise ValueError('Signed QA evidence missing')
 subprocess.run([sys.executable,str(REPO/'scripts/import_ddtp_sv.py'),
                 '--qa',str(qa),'--checks',str(ROOT/'DDTP-signed-semantic-checks.jsonl'),
                 '--release',release,'--output',str(output)],check=True,timeout=180)
 print('Flagged signed units excluded',exclude_flagged_signed_units(output, ROOT),flush=True)


def exclude_flagged_signed_units(output, root):
 """Exclude exact signed pairs with newer source-bound semantic findings."""
 from ddtp_queue_correct_worker import candidate_sha, sha
 rejected=set()
 for report in root.glob('DDTP-signed-present-alternative-semantics-*.json'):
  evidence=report.with_name(report.name.replace(
      'alternative-semantics-', 'alternative-evidence-'))
  data=json.loads(report.read_text())
  if hashlib.sha256(evidence.read_bytes()).hexdigest()!=data['evidence_sha256']:
   raise ValueError('Signed alternative evidence changed')
  rows=json.loads(evidence.read_text())['rows']
  by_key={(r['package'],r['signed_source_sha256'],r['signed_candidate_sha256']):r for r in rows}
  for finding in data['findings']:
   if finding['status']!='correction_recommended':continue
   key=(finding['package'],finding['signed_source_sha256'],finding['signed_candidate_sha256'])
   old=by_key[key]
   if (sha(old['original_short'],old['original_long'])!=key[1]
       or candidate_sha(dict(candidate_short=old['signed_short'],
                             candidate_long=old['signed_long']))!=key[2]):
    raise ValueError('Signed alternative revision changed')
   for field in ('short','long'):
    rejected.add((old['original_'+field],old['signed_'+field]))
 if not rejected:return 0
 tree=ET.parse(output); body=tree.getroot().find('body'); removed=0
 for tu in list(body):
  if tu.tag!='tu':continue
  variants={v.get('{http://www.w3.org/XML/1998/namespace}lang'):v.findtext('seg')
            for v in tu.findall('tuv')}
  if (variants.get('en'),variants.get('sv')) in rejected:
   body.remove(tu);removed+=1
 if removed:
  ET.indent(tree,space='  ')
  tree.write(output,encoding='utf-8',xml_declaration=True)
 return removed

def push_with_rebase():
 """Retry a concurrent remote update without overwriting other work."""
 for attempt in range(3):
  try:
   git('push','-q','origin','HEAD:main')
   return
  except subprocess.CalledProcessError:
   if attempt==2:raise
   previous=git('rev-parse','origin/main').strip()
   git('fetch','-q','origin','main')
   if git('rev-parse','origin/main').strip()==previous:
    raise
   try:
    git('rebase','origin/main')
   except subprocess.CalledProcessError:
    git('rebase','--abort')
    raise

def main():
 with (REPO.parent/'.ddtp-swedish-tm-sync.lock').open('a') as lock:
  try:fcntl.flock(lock,fcntl.LOCK_EX|fcntl.LOCK_NB)
  except BlockingIOError:return
  if git('status','--porcelain','--untracked-files=no').strip():
   raise RuntimeError('Tracked checkout changes require reconciliation')
  git('fetch','-q','origin','main')
  git('rebase','origin/main')
  with tempfile.TemporaryDirectory(prefix='.ddtp-tm-export-', dir=ROOT) as tmp:
   recorded=Path(tmp)/'sv-ddtp-recorded.tmx'
   offline=Path(tmp)/'sv-ddtp-offline-reviewed.tmx'
   signed=Path(tmp)/'sv-ddtp.tmx'
   manual=Path(tmp)/'sv-ddtp-assistant-checked.tmx'
   live=Path(tmp)/'sv-ddtp-live-reviewed.tmx'
   live_source=Path(tmp)/'sv-ddtp-live-source-checked.tmx'
   advisory=Path(tmp)/'sv-ddtp-advisory.tmx'
   local_comparison=Path(tmp)/'sv-ddtp-local-comparisons.tmx'
   signed_export(signed)
   from ddtp_signed_ordered_tmx import export as ordered_export
   ordered=Path(tmp)/'sv-ddtp-signed-ordered.tmx'
   print('Signed ordered units',ordered_export(ordered),flush=True)
   if not manual_signed_export(ROOT,manual):
    raise ValueError('Empty assistant-checked signed TMX')
   print('Live reviewed units',live_reviewed_export(ROOT,live),flush=True)
   print('Live source checked units',live_source_export(ROOT,live_source),flush=True)
   subprocess.run([sys.executable,str(REPO/'scripts/import_ddtp_recorded_sv.py'),
                   '--workspace',str(ROOT),'--output',str(recorded)],check=True,timeout=180)
   print('Offline units',offline_export(offline),flush=True)
   print('Advisory units',advisory_export(ROOT,advisory),flush=True)
   print('Local comparison units',local_comparison_export(ROOT,local_comparison),flush=True)
   # Historical recorded evidence remains intact. Do not reintroduce a flagged
   # signed pair through another reviewed or advisory export.
   for file in (offline,manual,live,live_source,advisory,local_comparison,ordered):
    print(file.name,'flagged units excluded',exclude_flagged_signed_units(file,ROOT),flush=True)
   for file in (signed,offline,manual,live,live_source,advisory,local_comparison,ordered):
    print(file.name,'independent-review exclusions',exclude_rejected_agent_units(file,ROOT),flush=True)
   for file in (recorded,offline,signed,manual,live,live_source,advisory,local_comparison,ordered):
    ids=set()
    for _,el in ET.iterparse(file,events=('end',)):
     if el.tag=='tu':
      key=el.attrib['tuid']
      if key in ids:raise ValueError('Duplicate TMX unit')
      ids.add(key);el.clear()
    if not ids:raise ValueError('Empty TMX')
    shutil.copyfile(file,REPO/file.name)
  doc=REPO/'DDTP.md'
  text=doc.read_text()
  if 'sv-ddtp-advisory.tmx' not in text:
   text+='\n## Local advisory comparisons\n\n`sv-ddtp-advisory.tmx` contains source-compared drafts with hash-bound five-tool QA. These units do not establish independent approval or publication.\n'
   doc.write_text(text)
  if 'sv-ddtp-local-comparisons.tmx' not in text:
   text+='\n## Local semantic comparisons\n\n`sv-ddtp-local-comparisons.tmx` contains exact signed-source drafts with recorded local semantic comparisons and five-tool QA. Publication and account approval are not asserted.\n'
   doc.write_text(text)
  if 'sv-ddtp-signed-ordered.tmx' not in text:
   text+='\n## Signed ordered reviews\n\n`sv-ddtp-signed-ordered.tmx` contains exact signed Forky text with the documented ordered account chain. It does not assert human attestation or post-publication review.\n'
   doc.write_text(text)
  git('add','sv-ddtp-signed-ordered.tmx','DDTP.md','sv-ddtp-recorded.tmx','sv-ddtp-offline-reviewed.tmx','sv-ddtp.tmx','sv-ddtp-assistant-checked.tmx','sv-ddtp-live-reviewed.tmx','sv-ddtp-live-source-checked.tmx','sv-ddtp-advisory.tmx','sv-ddtp-local-comparisons.tmx')
  if git('diff','--cached','--name-only').strip():
   git('-c','user.name=Codex','-c','user.email=codex@localhost','commit','-q','-m','Refresh Swedish DDTP translation memories')
  push_with_rebase()
if __name__=='__main__':main()
