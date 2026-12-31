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
EXPECTED_SOURCE = {'libvbr2': 'b509ef3b3ff7533cfd176a05ff32536f01bf9697ae8be84acd49656659b2f086', 'librbl1': '700c91d0fdeb711f55adab91ddd2b7a2ea7bc5d9eceb892989412abc25c07f26', 'firefox-esr-l10n-pt-br': 'd7a5fa36c65638de71424ea5cccaa23a67f20aaf34efe99c7c839276b1233462', 'python3-jsonpatch': 'bf0f440737fa225eec17693e008c3ef038f4e54c2badc963e0abbf629dcda847', 'clamtk': '2b82d46fae4f803c30790868a81fa57ea42372769e8e3f2a054785cc5bd211e2'}  # gitleaks:allow - public source SHA256
TEXT = {'libvbr2': ['Vouch By Reference-bibliotek (VBR)', ['OpenDKIM-projektet är ett samarbete för att utveckla och underhålla ett C-bibliotek för DKIM-medvetna program och en milter med öppen källkod för tjänsten DomainKeys Identified Mail (DKIM).', 'Detta paket tillhandahåller ett bibliotek som implementerar RFC 5518 Vouch By Reference (VBR), ett protokoll för domänrykte mellan jämbördiga parter baserat på DKIM-signerade domäner.', 'Vouch By Reference, eller VBR, är ett protokoll för att lägga till tredjepartscertifiering av e-post. VBR låter oberoende tredje parter certifiera ägaren till ett domännamn som är förknippat med mottagen e-post. VBR kan användas var som helst längs e-postens väg av en mottagande modul som stöder det, antingen i hanteringstjänsten eller i slutanvändarens programvara.']], 'librbl1': ['Bibliotek för frågor till realtidsblocklistor (RBL)', ['OpenDKIM-projektet är ett samarbete för att utveckla och underhålla ett C-bibliotek för DKIM-medvetna program och en milter med öppen källkod för tjänsten DomainKeys Identified Mail (DKIM).', 'Detta paket tillhandahåller ett bibliotek för att implementera OpenDKIM:s RBL-system.']], 'firefox-esr-l10n-pt-br': ['Språkpaket på brasiliansk portugisiska för Firefox ESR', ['Firefox ESR är en kraftfull, utbyggbar webbläsare med stöd för modern webbteknik.', 'Detta paket innehåller översättningen av Firefox ESR till brasiliansk portugisiska.']], 'python3-jsonpatch': ['Bibliotek för att tillämpa JSON-patchar – Python 3.x', ['Python-json-patch är en Python-modul (ett bibliotek) för att tillämpa JSON-patchar enligt IETF:s utkast till specifikation.', 'Från IETF:s webbplats:', 'JavaScript Object Notation (JSON) [RFC4627] är ett vanligt format för utbyte och lagring av strukturerade data. HTTP PATCH [RFC5789] utökar Hypertext Transfer Protocol (HTTP) [RFC2616] med en metod för att utföra partiella ändringar av resurser.', 'JSON Patch är ett format (identifierat med medietypen "application/json-patch") för att uttrycka en följd av operationer som ska tillämpas på ett mål-JSON-dokument, avsett för användning med HTTP-metoden PATCH.', 'Formatet är också användbart i andra fall då det är nödvändigt att göra partiella ändringar i ett JSON-dokument.', 'Detta paket tillhandahåller modulen för Python 3.x.']], 'clamtk': ['Grafiskt gränssnitt för ClamAV', ['ClamTk är ett grafiskt gränssnitt för Clam Antivirus.', 'Det är utformat för att vara en lättanvänd och resurssnål virusskanner för Linux-system som körs på begäran.', 'Stöd för snabbmenyer i KDE:s Plasma-skrivbord (filhanteraren Dolphin) och för sändning från Nemo och Thunar ingår. Stöd för snabbmenyer i GNOME (filhanteraren Nautilus) finns på grund av ytterligare beroenden i ett separat paket, clamtk-gnome.']]}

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
  if name == 'kde-config-screenlocker':
   parts = long.split('\n .\n')
   parts[3] = (' Information om PAM finns på dess webbplats\n'
               '       http://www.kernel.org/pub/linux/libs/pam/\n'
               ' Trots webbadressen är informationen inte specifik för Linux.')
   long = '\n .\n'.join(parts)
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
    db.execute("INSERT OR IGNORE INTO jobs(package,source,candidate,rank,release,item,status,evidence) VALUES(?,?,?,?,?,?,'assistant_compared',?)",(name,source,new,rank,release,json.dumps(item,ensure_ascii=False),json.dumps(entry,ensure_ascii=False)))
   print(name,'local comparison recorded',flush=True)
 db.close()

if __name__=='__main__':main()
