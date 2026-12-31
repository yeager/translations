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
EXPECTED_SOURCE = {'langford-dkms': '437c0cd176cbd8ab0d2ea99c818bec1bba0d78098a28b241d429b8a060e7ad38', 'librtmp-dev': '9d16d190aed58594ebe0ae77d72ef0d2176b8da622081449c9276343f78e60a1', 'qemu-user-binfmt': '24d92c671a0a5680fa30547eaadc5c365baecfa8429a70061e07bb103a12a904', 'libpbkdf2-tiny-perl': '88da9fa4f71be06fc4768259e78aafdf2a9551f1fd7bb24446ebb462a9fea4f7', 'libnet-openid-consumer-perl': 'b361595325d6b582559d396b498b8f06c64d3102f5e413e44c59afd8067fab8e', 'elpa-rainbow-delimiters': '23ff9d14b68dd953880e86f5a1d8b74bd47d072d40584ee55b19b31e4178d34d'}  # gitleaks:allow - public source SHA256
TEXT = {'langford-dkms': ['Kärndrivrutiner för demodulatorkortet Noctar IQ från Per Vices', ['Detta paket innehåller källkoden och byggskripten för drivrutinen som behövs för att använda demodulatorkortet ”Noctar” (tidigare ”Phi”) från Per Vices.', 'Om du är osäker på om du behöver detta paket så behöver du det inte.']], 'librtmp-dev': ['Verktyg för RTMP-strömmar (utvecklingsfiler)', ['Ett litet program som sparar medieinnehåll som strömmas över RTMP-protokollet (till exempel BBC:s iPlayer i hög kvalitet). Om du anger en RTMP-URL sparas en flv-fil som kan spelas upp eller konverteras med vanliga verktyg.', 'Detta paket innehåller de utvecklingsbibliotek och huvudfiler som behövs för program som ska kompileras med librtmp.']], 'qemu-user-binfmt': ['binfmt-registrering för QEMU i användarläge', ['QEMU är en snabb processoremulator som för närvarande stöder Alpha, ARM, CRIS, i386, LoongArch, M68k (ColdFire), MicroBlaze, MIPS, PowerPC, RISC-V, S390x, SH4, SPARC, x86-64, Xtensa och andra arkitekturer. Med dynamisk översättning uppnås god hastighet samtidigt som QEMU är lätt att porta till nya värdprocessorer.', 'Detta paket tillhandahåller registrering av binfmt-stöd för emuleringsprogrammen i användarläge från qemu-user. Paketet innehåller inga ytterligare binärfiler, bara (symboliska) länkar till binfmt-registreringsdata i /usr/lib/binfmt.d/ så att de automatiskt läses in av till exempel systemd. De faktiska filerna tillhandahålls av paketet qemu-user.']], 'libpbkdf2-tiny-perl': ['Minimalistisk PBKDF2 (RFC 2898) med HMAC-SHA1 eller HMAC-SHA2', ['PBKDF2::Tiny tillhandahåller en minimal implementation av PBKDF2 med HMAC-SHA1 eller HMAC-SHA2 på färre än 100 kodrader. För Perl-versioner senare än 5.10 krävs inga andra moduler än kärnmodulerna.']], 'libnet-openid-consumer-perl': ['Bibliotek för användning av OpenID-identiteter', ['Net::OpenID::Consumer är Perl-gränssnittet för användarsidan av OpenID, ett distribuerat identitetssystem där du visar att du äger en URL som sedan fungerar som din identitet.']], 'elpa-rainbow-delimiters': ['Emacs-läge som färgkodar avgränsare efter djup', ['rainbow-delimiters är ett läge som liknar ”rainbow parentheses” och markerar avgränsare som parenteser, hakparenteser och klammerparenteser efter deras djup. Varje efterföljande nivå markeras med en annan färg. Det gör det lätt att hitta matchande avgränsare, orientera sig i koden och se på vilken nivå satser befinner sig.', 'Stor omsorg har lagts på att göra läget snabbt. Du bör inte märka någon förändring i rullnings- eller redigeringshastighet när det är aktiverat, ens i språk med många avgränsare som Clojure eller Emacs Lisp. Det kan användas med vilket språk som helst.', 'Du kan anpassa färgerna som rainbow-delimiters använder. Standardfärgerna är avsiktligt diskreta och tillräckligt diskreta för att läget ska vara värt att prova även om du vanligtvis inte gillar lägen med regnbågsfärgade parenteser. Flera stora färgteman, som Zenburn och Solarized, har lagt till egna utseenden för läget.']]}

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
