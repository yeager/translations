#!/usr/bin/env python3
"""Publish recorded DDTP memory and separately labelled offline comparisons."""
import fcntl, hashlib, json, os, shutil, sqlite3, subprocess, sys, tempfile
import xml.etree.ElementTree as ET
from pathlib import Path
from ddtp_workbench_semantic_stage import comparison_metadata

ROOT=Path(__file__).resolve().parent
REPO=Path.home()/'.local/share/ddtp-swedish-tm-sync'
DB=ROOT/'.ddtp-offline-review/queue.sqlite3'

def digest(a,b):
 return hashlib.sha256((a+'\n'+b).encode()).hexdigest()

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
   subprocess.run([sys.executable,str(REPO/'scripts/import_ddtp_recorded_sv.py'),
                   '--workspace',str(ROOT),'--output',str(recorded)],check=True,timeout=180)
   print('Offline units',offline_export(offline),flush=True)
   for file in (recorded,offline):
    ids=set()
    for _,el in ET.iterparse(file,events=('end',)):
     if el.tag=='tu':
      key=el.attrib['tuid']
      if key in ids:raise ValueError('Duplicate TMX unit')
      ids.add(key);el.clear()
    if not ids:raise ValueError('Empty TMX')
    shutil.copyfile(file,REPO/file.name)
  git('add','sv-ddtp-recorded.tmx','sv-ddtp-offline-reviewed.tmx')
  if git('diff','--cached','--name-only').strip():
   git('-c','user.name=Codex','-c','user.email=codex@localhost','commit','-q','-m','Refresh recorded and offline Swedish DDTP memory')
  push_with_rebase()
if __name__=='__main__':main()
