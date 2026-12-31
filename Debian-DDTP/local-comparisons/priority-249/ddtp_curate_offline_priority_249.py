#!/usr/bin/env python3
"""Correct eleven source-compared drafts, then run all local QA tools."""
import hashlib
import json
import subprocess
import sys
import textwrap
import time
from ddtp_offline_review import ROOT, SPOOL, connect
from ddtp_queue_correct_worker import sha, candidate_sha
from ddtp_send_parallel import validate
from ddtp_structure_gate import structure_issues
from ddtp_surface_language import issues

# Exact source revisions and source-compared translations.
EXPECTED_SOURCE = {'python3-nipype': 'c8e3c2229f8e85f1dcf99c5e46a6c4763f3849b60b2bfd05ef8baf1e2d21897c', 'orthanc-dicomweb': '5dd154c4dc94fa97f6a078b213bc300ac63d25e248e9d800246a84d24542299f', 'r-bioc-rhtslib': 'c017b9a8aa1ba7328ebd99670008c2b85d3a150caadb31dfeafab30cfc1e5605', 'clustalo': 'bac5612dde4c44bd9769a2a0686566d9d727f3e2a799eb4e45cea355d4209791'}  # gitleaks:allow (public source SHA-256 hashes)
TEXT = {'python3-nipype': ['Analysflöden för neurobilddata i Python 3', ['Nipype kopplar samman Python med andra paket för neurobildanalys och skapar ett API för att specificera ett fullständigt analysflöde i Python. För närvarande har det gränssnitt för SPM, FSL, AFNI och Freesurfer, men det kan utökas till andra paket, såsom lipsia.']], 'orthanc-dicomweb': ['Insticksmodul för att utöka Orthanc med stöd för WADO och DICOMweb', ['Orthanc DICOMweb är en insticksmodul till Orthanc, ett lättviktigt, REST-baserat och leverantörsoberoende arkiv för medicinska bilder. Den utökar Orthancs kärna med stöd för standarderna WADO (numera WADO-URI) och DICOMweb (QIDO-RS, STOW-RS, WADO-RS).']], 'r-bioc-rhtslib': ['HTSlib, bibliotek för sekvensering med hög kapacitet, som R-paket', ['Detta paket innehåller version 1.18 av C-biblioteket HTSlib för sekvensanalys med hög kapacitet. Paketet är främst användbart för utvecklare av andra R-paket som vill använda HTSlib. Bakgrund och instruktioner för användning av paketet finns i vinjetten vignette(package="Rhtslib", "Rhtslib").']], 'clustalo': ['Allmänt program för multipel sekvensalignering av proteiner', ['Clustal Omega är ett allmänt program för multipel sekvensalignering (MSA), främst av aminosyrasekvenser. Det ger aligneringar av hög kvalitet och kan hantera datamängder med hundratusentals sekvenser på rimlig tid genom att använda flera processorer där sådana finns tillgängliga.']]}

def main():
 db = connect()
 selected = []
 for name, (short, paras) in TEXT.items():
  row = db.execute("SELECT source,candidate,item,rank,release FROM jobs WHERE package=? AND source=? AND status IN ('model_pending','needs_check','assistant_compared') ORDER BY CASE WHEN status IN ('model_pending','needs_check') THEN 0 ELSE 1 END,rank LIMIT 1", (name, EXPECTED_SOURCE[name])).fetchone()
  if not row:
   continue
  source, old, raw, rank, release = row
  item = json.loads(raw)
  if sha(item['original_short'],item['original_long']) != source or candidate_sha(item) != old:
   raise ValueError('Revision mismatch: '+name)
  long = '\n .\n'.join(textwrap.fill(p,79,initial_indent=' ',subsequent_indent=' ',break_long_words=False,break_on_hyphens=False) for p in paras)
  revised = dict(item,candidate_short=short,candidate_long=long,language_checked=True,second_pass_checked=False,advisory_only=True)
  validate(revised)
  if structure_issues(item['original_long'],long) or issues(revised):
   raise ValueError('Language gate: '+name+' '+str(issues(revised)))
  selected.append((name,source,old,revised,rank,release))
 if not selected:
  return
 rows=[r[3] for r in selected]
 token=hashlib.sha256(json.dumps(rows,sort_keys=True,ensure_ascii=False).encode()).hexdigest()[:20]
 batch=SPOOL/('batch-'+token+'.json')
 if not batch.exists():
  batch.write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
 subprocess.run([sys.executable,str(ROOT/'ddtp_alla_granskningar.py'),str(batch)],check=True,cwd=ROOT,timeout=900)
 report=json.loads(batch.with_name(batch.stem+'-alla-granskningar.json').read_text())
 assert report['batch_sha256']==hashlib.sha256(batch.read_bytes()).hexdigest()
 checks={r['package']:r for r in report['rows']}
 with db:
  for name,source,old,item,rank,release in selected:
   q=checks[name]; new=candidate_sha(item)
   if not q['all_five_reports_current'] or q['lint_errors'] or q['candidate_sha256']!=new or q['source_sha256']!=source:
    print(name,'QA rejected',flush=True)
    continue
   updated=db.execute("UPDATE jobs SET status='superseded' WHERE package=? AND source=? AND candidate=? AND status IN ('model_pending','needs_check','assistant_compared')",(name,source,old)).rowcount
   if not updated:continue
   entry=dict(package=name,source_sha256=source,candidate_sha256=new,item=item,status='local_assistant_compared',compared_at=time.time(),independent_account_review=False,manual_note='Assistant compared the complete source and corrected Swedish text, including technical names and paragraph coverage.')
   if new==old:
    db.execute("UPDATE jobs SET status='assistant_compared',item=?,evidence=?,retry=0 WHERE package=? AND source=? AND candidate=?",(json.dumps(item,ensure_ascii=False),json.dumps(entry,ensure_ascii=False),name,source,new))
   else:
    db.execute("INSERT INTO jobs(package,source,candidate,rank,release,item,status,evidence) VALUES(?,?,?,?,?,?,'assistant_compared',?) ON CONFLICT(package,source,candidate) DO UPDATE SET item=excluded.item,evidence=excluded.evidence,status=excluded.status,retry=0 WHERE jobs.status='superseded'",(name,source,new,rank,release,json.dumps(item,ensure_ascii=False),json.dumps(entry,ensure_ascii=False)))
   print(name,'local comparison recorded',flush=True)
 db.close()

if __name__=='__main__':main()
