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
EXPECTED_SOURCE = {'dovecot-lmtpd': '82bff00eb396aa9561d897c776bb27614a8c5382497fbb7454956d73d6cbb2c4', 'bleachbit': '0147eed20f734f00835e7263678f48cdbe0a523a4c520047da55947ce577eff1', 'libngtcp2-dev': 'efaee121e527879b1ba77f0e571b94c3fe522d0e01b7450c8f4c7acb38e9fda6', 'pacemaker-common': 'dbc084389a0d2a246f86c16d91341b9d34c71407d9693997537508408e807274', 'kea-common': '235a87029418efef2cad18f41da7a91bbf949bb4e83fcf50bf564bfab042ea60', 'pacemaker-resource-agents': 'af0c2cce82c371d1e631ed44bb8afffdb98ab014aedc3dcf9059b37bac3ee0b2', 'glab': '965142e843647569f1aef2c87e5a9686089ce07eeacfc42d342d851320312574'}  # gitleaks:allow (public source hashes)
TEXT = {'dovecot-lmtpd': ['Säker POP3/IMAP-server – LMTP-server', ['Dovecot är en e-postserver vars främsta mål är säkerhet och extrem tillförlitlighet. Den anstränger sig för att hantera alla feltillstånd och kontrollera att alla data är giltiga, vilket gör att den nästan aldrig kraschar. Den stöder mbox/Maildir och sina egna dbox/mdbox och bör också vara ganska snabb, utbyggbar och portabel.', 'Detta paket innehåller Dovecots LMTP-server.']], 'bleachbit': ['Ta bort onödiga filer från systemet', ['BleachBit tar bort onödiga filer för att frigöra värdefullt diskutrymme, värna om integriteten och rensa skräp. Det tar bort cache, internethistorik, tillfälliga filer, kakor och trasiga genvägar.', 'Det kan rensa bland annat Adobe Reader, Bash, Beagle, Epiphany, Firefox, Flash, GIMP, Google Earth, Java, KDE, OpenOffice.org, Opera, RealPlayer, rpmbuild, Second Life Viewer, VIM och XChat.', 'Utöver att radera skräpfiler skriver BleachBit över ledigt diskutrymme för att dölja tidigare raderade filer av integritetsskäl och förbättra komprimering av avbilder. Det kompakterar Firefox-databaser för bättre prestanda utan att radera data och strimlar valfria filer säkert.']], 'libngtcp2-dev': ['Utvecklingsfiler för QUIC-protokollbiblioteket', ['Projektet ngtcp2 är en implementation av QUIC-protokollet som standardiserats i RFC 9000.', 'QUIC är ett transportprotokoll som multiplexar dataströmmar över UDP och ger anslutningar med låg latens som är säkra och tillförlitliga.', 'Detta paket innehåller utvecklingsfilerna.']], 'pacemaker-common': ['Gemensamma filer för klusterresurshanteraren', ['I grunden är Pacemaker en distribuerad ändlig tillståndsmaskin som kan samordna start och återhämtning för inbördes beroende tjänster på en uppsättning maskiner.', 'Pacemaker känner till många olika resurstyper (OCF, SYSV, systemd) och kan noggrant modellera relationerna mellan dem, såsom samlokalisering och ordning.', 'Det kan till och med använda teknik som Docker för att automatiskt isolera de resurser som klustret hanterar.', 'Detta paket innehåller gemensamma infrastrukturfiler och datafiler för Pacemakers demoner och verktyg.']], 'kea-common': ['Gemensamma bibliotek för DHCP-servern Kea', ['Kea är en DHCP-server för IPv4 och IPv6 som utvecklats av Internet Systems Consortium.', 'Detta paket tillhandahåller gemensamma bibliotek som används av Keas servrar och verktyg.']], 'pacemaker-resource-agents': ['Allmänna resursagenter för klusterresurshanteraren', ['I grunden är Pacemaker en distribuerad ändlig tillståndsmaskin som kan samordna start och återhämtning för inbördes beroende tjänster på en uppsättning maskiner.', 'Pacemaker känner till många olika resurstyper (OCF, SYSV, systemd) och kan noggrant modellera relationerna mellan dem, såsom samlokalisering och ordning.', 'Det kan till och med använda teknik som Docker för att automatiskt isolera de resurser som klustret hanterar.', 'Detta paket innehåller Pacemakers resursagenter som inte kräver åtkomst till klusterstacken och därför även kan användas av fjärrdemonen.']], 'glab': ['Kommandoradsgränssnitt för GitLab-instanser', ['GLab är ett GitLab-verktyg med öppen källkod som ger dig GitLab i terminalen där du redan arbetar med Git och din kod, så att du slipper växla mellan fönster och webbläsarflikar. Arbeta med ärenden och sammanslagningsbegäranden och följ körande arbetsflöden direkt från kommandoradsgränssnittet.', 'glab finns för arkiv på GitLab.com och för egenhanterade GitLab-instanser. Det stöder flera autentiserade GitLab-instanser och identifierar automatiskt det autentiserade värdnamnet från tillgängliga fjärrarkiv i den aktuella Git-katalogen.']]}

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
