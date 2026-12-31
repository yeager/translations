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
EXPECTED_SOURCE = {'libobject-pad-perl': '702a2cc68d31967acd2b7f6dfc05aa360385c1668e430c7ce0c53b6b5b081f6c', 'android-sdk-common': 'c8a52b9669d12d3346557099e73ee0ff4abe9deb84a4954011ae8fc8b86ae4f7', 'node-diff': '95a49661c4785b558c78a74c29fe024a694a2a3bb0f752fc891ab414ac2b58e6', 'python3-hid': '553e084602640aef856ea7271abe6369ae0cfe87007b4d16a543c0bf5d26e9ba', 'libsql-abstract-perl': 'e6f802ac69c3247a5773790adabaca56930ff7e3cdffb2d89967619c5af3d96e', 'node-which': 'a8e5c8811d640b4c25d065f332b59d62fdfe8a5e2a54d2cbd460aa147148d32a', 'node-decamelize': '3b5f78ae923197e9bb979cf8228c856b67c0dffec2142aa94aa75b76bedcf2ef'}  # gitleaks:allow (public source hashes)
TEXT = {'libobject-pad-perl': ['Modul med enkel syntax för objekt med lexikala fält', ['Object::Pad erbjuder en enkel syntax för att skapa objektklasser som använder privata variabler som liknar lexikala variabler som medlemsfält i objekten.', 'Klasser får automatiskt en konstruktormetod med namnet new som hjälper till att skapa objektinstanser. Den kan reagera på angivna argument, automatiskt tilldela fält värden och anropa andra kodblock som klassen tillhandahåller.']], 'android-sdk-common': ['Gemensamma filer för Android SDK:s grundläggande verktyg', ['Android SDK innehåller olika verktyg som hjälper dig att utveckla mobilprogram för Android-plattformen. Verktygen delas in i tre grupper, SDK Tools, Platform-tools och Build-tools.', 'SDK Tools är plattformsoberoende och behövs oavsett vilken Android-plattform du utvecklar för. Det är den grundläggande verktygsuppsättningen i Android SDK.', 'Detta paket tillhandahåller gemensamma filer för Android SDK Tools.']], 'node-diff': ['Implementering av textjämförelse i JavaScript', ['Node är en händelsebaserad JavaScript-motor på serversidan.', 'jsdiff är en implementering av textjämförelse i JavaScript baserad på algoritmen som föreslås i ”An O(ND) Difference Algorithm and its Variations” (Myers, 1986): <http://citeseerx.ist.psu.edu/viewdoc/summary?doi=10.1.1.4.6927>.']], 'python3-hid': ['Cython 3-gränssnitt till hidapi', ['HIDAPI är ett plattformsoberoende bibliotek som låter program kommunicera med USB- och Bluetooth-enheter av HID-klass. HIDAPI kan byggas som ett delat bibliotek eller bäddas in direkt i ett målprogram genom att lägga till en källkodsfil per plattform och en huvudfil.', 'Detta paket innehåller HIDAPI för Python 3.']], 'libsql-abstract-perl': ['Modul för att generera SQL från datastrukturer i Perl', ['SQL::Abstract är en Perl-modul som låter utvecklare generera SQL från datastrukturer i Perl och som inspirerats av DBIx::Abstract. Syftet är att tillhandahålla abstrakta metoder för att generera SQL samtidigt som man behåller full kontroll över satsreferenserna.', 'Det finns många viktiga skillnader mellan denna modul och DBIx::Abstract, särskilt när det gäller WHERE-satser. Viktigast är en ny utformning som ska göra det enklare och förhoppningsvis mer intuitivt att generera SQL från datastrukturer i Perl. Grundtanken är att modulen gör det du avser utifrån de datastrukturer du anger. Den största fördelen är att du inte behöver ändra koden varje gång dina data ändras.']], 'node-which': ['Plattformsoberoende ”which”-modul för Node.js', ['node-which hittar den första förekomsten av en angiven körbar fil i miljövariabeln PATH och efterliknar beteendet hos standardprogrammet ”which”. node-which stöder alla plattformar som stöds av Node.js.', 'Detta är enbart modulen, eftersom binärfilen är helt oanvändbar.', 'Node.js är en händelsebaserad JavaScript-motor på serversidan.']], 'node-decamelize': ['Omvandla en sträng i camelCase till gemener med valfri avskiljare', ['Modulen omvandlar en sträng i camelCase till en sträng med gemener och en valfri avskiljare. Exempelvis unicornRainbow → unicorn_rainbow.', 'Node.js är en händelsebaserad JavaScript-motor på serversidan.']]}

def main():
 db = connect()
 selected = []
 for name, (short, paras) in TEXT.items():
  row = db.execute("SELECT source,candidate,item,rank,release FROM jobs WHERE package=? AND source=? AND status IN ('model_pending','needs_check','qa_pending','assistant_compared','local_compared') ORDER BY CASE WHEN status IN ('model_pending','needs_check','qa_pending') THEN 0 ELSE 1 END,rank LIMIT 1", (name, EXPECTED_SOURCE[name])).fetchone()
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
   updated=db.execute("UPDATE jobs SET status='superseded' WHERE package=? AND source=? AND candidate=? AND status IN ('model_pending','needs_check','qa_pending','assistant_compared','local_compared')",(name,source,old)).rowcount
   if not updated:continue
   entry=dict(package=name,source_sha256=source,candidate_sha256=new,item=item,status='local_assistant_compared',compared_at=time.time(),independent_account_review=False,manual_note='Assistant compared the complete source and corrected Swedish text, including technical names and paragraph coverage.')
   if new==old:
    db.execute("UPDATE jobs SET status='assistant_compared',item=?,evidence=?,retry=0 WHERE package=? AND source=? AND candidate=?",(json.dumps(item,ensure_ascii=False),json.dumps(entry,ensure_ascii=False),name,source,new))
   else:
    db.execute("INSERT INTO jobs(package,source,candidate,rank,release,item,status,evidence) VALUES(?,?,?,?,?,?,'assistant_compared',?) ON CONFLICT(package,source,candidate) DO UPDATE SET item=excluded.item,evidence=excluded.evidence,status=excluded.status,retry=0 WHERE jobs.status='superseded'",(name,source,new,rank,release,json.dumps(item,ensure_ascii=False),json.dumps(entry,ensure_ascii=False)))
   print(name,'local comparison recorded',flush=True)
 db.close()

if __name__=='__main__':main()
