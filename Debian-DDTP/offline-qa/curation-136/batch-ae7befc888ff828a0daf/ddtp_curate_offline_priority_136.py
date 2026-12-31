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
EXPECTED_SOURCE = {'libhackrf0': 'b00485065f8bc0adc4dfeea82cbcfe33eef55d3d1c3798403ce8efdde68f4dd3', 'libbladerf2': 'e1c9cecee1309d9267ae439bb20039962c1b0d4f916da1206252e8fbf9423c82', 'tigervnc-standalone-server': 'a88b74144395f1c017d07f9d4a8fda246060d2d64a11790267b82f72277c08e5', 'multipath-tools': 'ae96dee0f4cc370ec451e45cac56ba93d722f6940e835039d638e2991f7447b0', 'libregexp-wildcards-perl': '09f7167fb4e84b2c6c3b36ec8e3c10e7c0b3a9d8a6a14c30b9e58cecdcd1186c', 'oddjob': '604ec13a2b102dc7e3639de073cc4f834fe8c6d6b693c2407593d7a75aebcfe3', 'libuser': '34d97aacfa689bbee8505fc49488033448254332e18d48a64986d9b26777f090', 'php8.6-gnupg': '19db429e8aec944ac106a55121468307836345eefbf38bad3e4b2562dd5b4fb2'}  # gitleaks:allow - public source SHA256
TEXT = {'libhackrf0': ['programvarudefinierad radioenhet – körbibliotek', ['HackRF är en programvarudefinierad radio med öppen källkod som kan ta emot och sända mellan 30 MHz och 6 GHz. HackRF har en bandbredd på 20 MHz. Det är en höghastighetsenhet för USB som får ström från USB-bussen.', 'Detta paket innehåller det delade biblioteket.']], 'libbladerf2': ['Nuand bladeRF – programvarudefinierad radioenhet', ['Nuand bladeRF är ett system för programvarudefinierad radio (SDR) med öppen källkod. Det består av en RF-sändtagare, en fältprogrammerbar grindmatris (FPGA), en mikrostyrenhet som driver ett USB 3.0-gränssnitt samt en uppsättning värdbibliotek och drivrutiner som underlättar samverkan med enheten.', 'Detta paket tillhandahåller värdbiblioteket.']], 'tigervnc-standalone-server': ['fristående VNC-server för virtuell nätverksdator', ['VNC står för Virtual Network Computing. Det är i huvudsak ett system för fjärrvisning som gör det möjligt att visa en dators ”skrivbordsmiljö” även från andra platser på internet och från en mängd olika datorarkitekturer. För detta ändamål implementerar det en klient/server-modell.', 'Detta paket tillhandahåller en fristående VNC-server som klienter kan ansluta till. Servern skapar en bildskärm som kan visas med en vncviewer.', 'Observera att servern inte behöver någon bildskärm. Du behöver en VNC-visare för att se något. Denna visare kan också finnas på en dator som kör ett annat operativsystem.']], 'multipath-tools': ['hantera åtkomst till blockenheter via flera sökvägar', ['Dessa verktyg underhåller enhetskartor för disksökvägar och reagerar på händelser för sökvägar och kartor.', 'Om du installerar detta paket kan du behöva ändra hur du anger blockenheter. Se README.Debian för mer information.']], 'libregexp-wildcards-perl': ['konverterar jokerteckenuttryck till reguljära Perl-uttryck', ['I många situationer vill användare ange mönster för matchning utan att behöva alla möjligheter hos reguljära uttryck. Jokertecken är en sådan uppsättning förenklade regler. Regexp::Wildcards konverterar jokerteckenuttryck till reguljära Perl-uttryck så att de kan användas för matchning.', 'Det hanterar jokertecknen * och ?, alternativ inom hakparenteser i Unix samt SQL-jokertecknen % och _. Vid behov kan det också behålla ursprungliga (...) -grupper eller ankare som ^ och $. Omvänt snedstreck (\\) används som escapetecken.', 'Typsätt som efterliknar beteendet hos Windows- och Unix-skal tillhandahålls också.']], 'oddjob': ['D-Bus-tjänst som kör särskilda uppgifter – demon', ['Oddjob är en D-Bus-tjänst som utför särskilda uppgifter åt klienter som ansluter till den och skickar begäranden via den systemomfattande meddelandebussen.', 'Detta paket innehåller oddjob-demonen.']], 'libuser': ['bibliotek för administration av användar- och gruppkonton – verktyg', ['Biblioteket libuser implementerar ett standardiserat gränssnitt för att hantera och administrera användar- och gruppkonton. Biblioteket använder utbytbara bakändar för att ansluta till sina datakällor.', 'Exempelprogram som utformats efter dem i sviten shadow password ingår, däribland lchsh, lchfn, lid, lnewusers, lgroupadd, luseradd, lgroupdel, luserdel, lusermod, lgroupmod, lchage och lpasswd.']], 'php8.6-gnupg': ['PHP-skal runt biblioteket gpgme', ['Detta PHP-tillägg tillhandahåller metoder för att samverka med gnupg.']]}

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
