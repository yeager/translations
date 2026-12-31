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
EXPECTED_SOURCE = {'libfeature-compat-class-perl': 'c2e131c7fbbdfb579210804ccac5073544c1211aeedb6e57a2d0bb2c0d98f987', 'syncthingtray': '5ef3bc2f5c7e41fd789a468314dc736835f1d2c5460ff8ce0285402097bae815', 'pdns-server': '567ee060f926b0b76388973ce94fca8882d04e9f6bfae1572d9673e0dd15d6f0'}  # gitleaks:allow (public source hashes)
TEXT = {'libfeature-compat-class-perl': ['Gör klassyntax tillgänglig', ['Feature::Compat::Class tillhandahåller det nya nyckelordet class och närbesläktade nyckelord (method, field och ADJUST) på ett framåtkompatibelt sätt.', 'Det finns en gren av Perls utvecklingskod som tillhandahåller denna syntax under funktionen class. Om allt går väl blir den tillgänglig i en stabil utgåva så småningom. På de Perl-versioner som innehåller funktionen aktiverar denna modul den helt enkelt.', 'På äldre Perl-versioner där syntaxen ännu inte finns i kärnan tillhandahålls den i stället av modulen Object::Pad. Den importeras med särskilda alternativ som ställer in den att enbart känna igen samma syntax som Perls kärnfunktion. Därmed fortsätter kod som använder den att fungera på den nyare Perl-versionen.']], 'syncthingtray': ['Skrivbordsintegration för Syncthing', ['Syncthing Tray är ett användarvänligt gränssnitt för Syncthing. Panelprogrammet innehåller en instrumentpanel och fjärrkontroller för Syncthing.', 'Detta paket gör Syncthing enklare att använda genom integration med skrivbordet. Ett välbekant skrivbordsgränssnitt gör det enklare att lägga till delade mappar och fjärrnoder och koppla dem till varandra. Det ger också snabb åtkomst till enhetens ID i form av en QR-kod så att telefoner enklare kan läggas till i nätverket.', 'Syncthing Tray används också ofta för att aktivera, övervaka och styra Syncthings systemd-tjänst. Dessutom finns programmet ”syncthingctl” som ytterligare en fjärrkontroll, vilket kan vara användbart i skript.', 'Syncthing är ett program för decentraliserad filsynkronisering och delning av mappar mellan jämbördiga noder. Det är ett alternativ till Dropbox, Google Drive och WebDAV. Syncthing uppfyller också (eller överträffar) de krav på filsynkronisering som användare av iCloud, ownCloud eller Nextcloud ställer.', 'Detta paket innehåller panelprogrammet och syncthingctl. Användare av KDE Plasma får bättre integration och ytterligare funktioner med paketet ”syncthingtray-kde-plasma”.']], 'pdns-server': ['Kraftfull och mångsidig namnserver', ['PowerDNS är en mångsidig namnserver som stöder ett stort antal olika bakändar, från enkla zonfiler till relationsdatabaser och algoritmer för lastbalansering och redundansväxling. PowerDNS strävar efter att betona hastighet och säkerhet.', 'Detta är den auktoritativa namnservern som besvarar frågor om de domäner den känner till. Du behöver också installera minst en bakände för att tillhandahålla data.']]}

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
