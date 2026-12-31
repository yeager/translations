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
EXPECTED_SOURCE = {'strongswan-starter': 'c0f72f9e122b16e94115465e9a4360e5d052c3524e1fbd945cccfd9a4f591d34', 'krb5-kdc-ldap': '4ee3ee06c87c15aba3504d7542679dbdf3889cf3f50f4ec5363095d6a8fa24a6', 'gss-ntlmssp': '754f0770c18c8893386845191bad55a5448b716fb4dcd63c2d9324329aaae5ed', 'libcli1.10t64': 'd9fda12bf1acb839f56abe878a3e05de88d8f6b5e483af6fadd7f6a1bc5400f8'}  # gitleaks:allow - public source SHA256
TEXT = {'strongswan-starter': ['startprogram och konfigurationsfilstolk för strongSwan-demonen', ['VPN-paketet strongSwan använder den inbyggda IPsec-stacken i standardkärnan för Linux och använder IKEv2-protokollet för att upprätta anslutningar.', 'Startprogrammet och det tillhörande skriptet ”ipsec” styr demonen charon från kommandoraden. Det tolkar ipsec.conf och läser in konfigurationerna i demonen.']], 'krb5-kdc-ldap': ['LDAP-insticksmodul för MIT:s nyckelserver Kerberos (KDC)', ['Kerberos är ett system för autentisering av användare och tjänster i ett nätverk. Kerberos är en betrodd tredjepartstjänst. Det innebär att det finns en tredje part (Kerberos-servern) som alla enheter i nätverket litar på, däribland användare och tjänster som vanligen kallas principaler.', 'Detta är MIT:s referensimplementation av Kerberos V5.', 'Detta paket innehåller LDAP-insticksmodulen för Kerberos nyckelserver (KDC) och tillhörande verktyg. Modulen gör det möjligt att lagra KDC-data i en LDAP-server i stället för i den förvalda lokala databasen. Den bör installeras på både primära och sekundära KDC-servrar som använder LDAP för lagring.']], 'gss-ntlmssp': ['NTLMSSP-mekanism för GSSAPI – MIT:s GSSAPI-insticksmodul', ['GSS-NTLMSSP är en insticksmodul för GSSAPI-mekanismer som implementerar NTLMSSP. NTLMSSP är en säkerhetsleverantör från Microsoft som implementerar olika versioner och varianter av NTLM-familjens utmanings- och svarsprotokoll.', 'GSS-NTLMSSP implementerar både NTLM och NTLMv2 samt alla de olika säkerhetsvarianter för nyckelutbyte som Microsoft har infört och dokumenterat genom åren.', 'Denna kod implementerar NTLMSSP-mekanismen som en inläsningsbar GSSAPI-mekanism och har testats med MIT Kerberos 1.11-implementation av GSSAPI.', 'Detta paket tillhandahåller MIT:s GSSAPI-insticksmodul.']], 'libcli1.10t64': ['emulerar ett Telnet-kommandoradsgränssnitt av Cisco-typ', ['libcli tillhandahåller en enhetlig kommandoradsmiljö av Cisco-typ för fjärrklienter, med vissa gemensamma funktioner mellan implementationerna.', 'Biblioteket används inte fristående. I stället lyssnar programvaran som använder det efter en Telnet-anslutning på en angiven port. Anslutningen lämnas sedan över till libcli för bearbetning.', 'libcli stöder kommandohistorik, redigering av kommandoraden och filtrering av kommandoutdata.']]}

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
    db.execute("INSERT OR IGNORE INTO jobs(package,source,candidate,rank,release,item,status,evidence) VALUES(?,?,?,?,?,?,'assistant_compared',?)",(name,source,new,rank,release,json.dumps(item,ensure_ascii=False),json.dumps(entry,ensure_ascii=False)))
   print(name,'local comparison recorded',flush=True)
 db.close()

if __name__=='__main__':main()
