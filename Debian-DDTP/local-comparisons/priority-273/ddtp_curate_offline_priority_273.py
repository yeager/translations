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
EXPECTED_SOURCE = {'mingw-w64-common': '924e15e7e846a5f1b575809516c1161f21d288c52c10439a88a18f3e64951cf7', 'rsyslog-gnutls': 'b1f0c8f6d844def296358a236c923fdcb1fb5aa549dcddfcf41969e67f884530', 'python3-sklearn-lib': '0ac608d0bb89431a6acc3aa18f902cdbeba07a947234bf130ca4f7551736e414', 'tint2': '8a6e8dea8a5fad10b30a3fcb524ca073e9d2d053aa2de9c9ed872a61781f0c16', 'fonts-adf-accanthis': '24ae057a577ac2df54a79e5174f151aee71b1b7065f5446f0621c0d055188da2', 'python3-intervaltree': '955ff10ff2044b9d4289b220fe6d6623289a662bb8e3f4d2682e19236a8b9395', 'ocaml-base': 'fb0a3d3836f3249bc7b18b51b037f2853ffdb6ba9e6243e40f9c75a2533d8b42', 'ladspa-sdk': 'f1d99ebddd2cdce8b70e9f80f2cf5189f1ab724684a1177e959ba54d17fc4672', 'libout123-0t64': '8522efc89fd71c491778e1ee25937f4d4c8cefa22e67c71a081b23549d3c410a'}  # gitleaks:allow (public source SHA-256 hashes)
TEXT = {'mingw-w64-common': ['Gemensamma filer för MinGW-w64', ['MinGW-w64 tillhandahåller en utvecklings- och körningsmiljö för 32- och 64-bitars Windows-program (x86 och x64) som använder Windows-API:t och GNU Compiler Collection (gcc).', 'Detta paket innehåller filer som är gemensamma för alla mål.']], 'rsyslog-gnutls': ['Stöd för TLS-protokollet i rsyslog (GnuTLS)', ['Detta nätströmsinsticksprogram gör att rsyslog kan skicka och ta emot krypterade syslog-meddelanden via IETF-standardprotokollet syslog-transport-tls med hjälp av GnuTLS.']], 'python3-sklearn-lib': ['Lågnivåimplementationer och bindningar för scikit-learn – Python 3', ['Detta är ett tilläggspaket för python-sklearn. Det tillhandahåller lågnivåimplementationer och anpassade Python-bindningar till biblioteket LIBSVM.', 'Detta paket innehåller Python 3-versionen.']], 'tint2': ['Lättviktig aktivitetsfält', ['Tint är en enkel panel eller ett aktivitetsfält som ursprungligen utformades för openbox3 men också bör fungera med andra fönsterhanterare. Aktivitetsfältet har inställningar för transparens och färger för teckensnitt, ikoner, kant och bakgrund. Det stöder även flera bildskärmar, anpassade musåtgärder och en inbyggd klocka. Tint byggde ursprungligen på ttm-kod. Sedan dess har stöd för batteriövervakning och systembricka lagts till.', 'Målet är att ge ett rent och diskret utseende med resurssnål kod och följa freedesktop-specifikationen.']], 'fonts-adf-accanthis': ['Typsnittet Accanthis från Arkandis Digital Foundry', ['Detta är typsnittet Accanthis från Arkandis Digital Foundry. Det är en antikva som utgör ett alternativ till Galliard och Horley Oldstyle.']], 'python3-intervaltree': ['Ändringsbart, självbalanserande intervallträd (Python 3)', ['Detta bibliotek innehåller en ändringsbar, självbalanserande intervallträdsimplementation för Python. Sökningar kan göras efter punkt, intervallöverlappning eller intervallinneslutning.', 'Det utformades för att märka text- och tidsintervall, där den nedre gränsen ingår men den övre inte gör det.', 'Detta paket installerar biblioteket för Python 3.']], 'ocaml-base': ['Körningssystem för körbara OCaml-bytekodsprogram', ['OCaml är ett funktionellt, statiskt typat programspråk i ML-familjen som erbjuder ett kraftfullt modulsystem som utökar Standard ML och ett funktionsrikt, klassbaserat objektsystem.', "Detta paket innehåller endast körningssystemet som behövs för att köra bytekodsprogram. Paketet 'ocaml' innehåller hela utvecklingssviten för Objective Caml."]], 'ladspa-sdk': ['Exempelverktyg för insticksarkitekturen linux-audio-dev', ['LADSPA är en fri standardspecifikation för insticksprogram för ljudeffekter.', 'Innehåller exempelinsticksprogram och programmen analyseplugin, listplugin och applyplugin samt ladspa.h, LADSPA-specifikationen.', 'Ange detta paket som byggberoende om du behöver ladspa.h.']], 'libout123-0t64': ['MPEG-ljudavkodare för lager 1/2/3 (delat libout123-bibliotek)', ['mpg123 är en ljudspelare och avkodare i realtid för MPEG 1.0/2.0/2.5 för lager 1, 2 och 3 (MPEG 1.0 lager 3 kallas även MP3).', 'Detta paket innehåller det delade out123-biblioteket.']]}

def main():
 db = connect()
 selected = []
 for name, (short, paras) in TEXT.items():
  row = db.execute("SELECT source,candidate,item,rank,release FROM jobs WHERE package=? AND source=? AND status IN ('model_pending','needs_check','qa_pending','assistant_compared') ORDER BY CASE WHEN status IN ('model_pending','needs_check','qa_pending') THEN 0 ELSE 1 END,rank LIMIT 1", (name, EXPECTED_SOURCE[name])).fetchone()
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
   updated=db.execute("UPDATE jobs SET status='superseded' WHERE package=? AND source=? AND candidate=? AND status IN ('model_pending','needs_check','qa_pending','assistant_compared')",(name,source,old)).rowcount
   if not updated:continue
   entry=dict(package=name,source_sha256=source,candidate_sha256=new,item=item,status='local_assistant_compared',compared_at=time.time(),independent_account_review=False,manual_note='Assistant compared the complete source and corrected Swedish text, including technical names and paragraph coverage.')
   if new==old:
    db.execute("UPDATE jobs SET status='assistant_compared',item=?,evidence=?,retry=0 WHERE package=? AND source=? AND candidate=?",(json.dumps(item,ensure_ascii=False),json.dumps(entry,ensure_ascii=False),name,source,new))
   else:
    db.execute("INSERT INTO jobs(package,source,candidate,rank,release,item,status,evidence) VALUES(?,?,?,?,?,?,'assistant_compared',?) ON CONFLICT(package,source,candidate) DO UPDATE SET item=excluded.item,evidence=excluded.evidence,status=excluded.status,retry=0 WHERE jobs.status='superseded'",(name,source,new,rank,release,json.dumps(item,ensure_ascii=False),json.dumps(entry,ensure_ascii=False)))
   print(name,'local comparison recorded',flush=True)
 db.close()

if __name__=='__main__':main()
