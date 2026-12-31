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
EXPECTED_SOURCE = {'liblog-any-perl': '5b0bd6f4d11722e3a422e16f63f54bb14d50fd3119bb019efa1d5ab620b1923d', 'libclass-isa-perl': 'b69a00b0806ad95d61f9681ddbc2ec8fff0f76796dd88b5de66e546fb99afb2b', 'python3-ipalib': '55d52a3f9ece7c70963a9d964058a68b31870a2fad1088f404962fd79226b376', 'systemd-boot-tools': 'e777bae908b4e0e80800d12d2e2446f280430b6ec2563a71bd82a0d870fb4e50', 'gnome-2048': '4dd3a821dcd10a121cb90b18e8878f5d84f97e1d67abc5126a29a8c03ee2b38b', 'erlang-eldap': '9a368c27fb00268faad3ccd4a41b605ba1cb14d56226a97915a8bd15565096b8', 'libspreadsheet-parseexcel-perl': '48532796faf73e405551ee9ac558ffef6b03d7a2c0d789d95d81eb45353a6e46', 'libgettextpo0': 'e9af1c79d4ae8620aa44e04e0183d73c0064ae1ecba712ec500938bb3cff562d'}
TEXT = {'liblog-any-perl': ['Perl-modul för säker och effektiv loggning av meddelanden', ['Log::Any gör det möjligt för CPAN-moduler att logga meddelanden på ett säkert och effektivt sätt samtidigt som applikationen får välja en loggningsmekanism, eller avstå från att välja en, såsom Log::Dispatch eller Log::Log4perl.', 'Log::Any kräver mycket lite resurser och har inga beroenden utöver Perl 5.6, vilket gör det lämpligt även för små CPAN-moduler. Som standard används ”null”-loggning, så att en modul kan logga utan att behöva bekymra sig om huruvida applikationen har valt, eller någonsin kommer att välja, en loggningsmekanism.', 'Applikationen kan i sin tur välja en eller flera loggningsmekanismer via Log::Any::Adapter.']], 'libclass-isa-perl': ['Rapporterar sökvägen för en klass arvsträd', ['Class::ISA returnerar en lista över de klasser som den aktuella klassen ärver från, i den ordning som Perl skulle söka efter en metod som inte är implementerad i den aktuella klassen. Listan innehåller inga dubbletter.']], 'python3-ipalib': ['FreeIPA-ramverk för central identitetshantering – delade Python 3-moduler', ['FreeIPA är en integrerad lösning för central hantering av identiteter (maskiner, användare, virtuella maskiner, grupper och autentiseringsuppgifter), policyer (konfigurationsinställningar och åtkomstkontrollinformation) och granskning (händelser, loggar och analys av dessa).', 'Denna Python 3-modul används av andra FreeIPA-paket.']], 'systemd-boot-tools': ['Enkel UEFI-starthanterare – verktyg', ['systemd-boot (förkortat sd-boot) är en enkel UEFI-starthanterare. Den tillhandahåller en textmeny för att välja vilken post som ska startas och en redigerare för kärnans kommandorad. Den stöder endast system med fast UEFI-programvara.', 'Detta paket innehåller olika verktyg för att hantera system som använder systemd-boot.']], 'gnome-2048': ['Skjutpusselspel', ['GNOME 2048 är en klon av Gabriele Cirullis 2048, ett pusselspel baserat på Veewo Studios 1024.', 'Flytta brickorna med någon av tangentbordets fyra piltangenter. När två brickor med samma tal rör vid varandra slås de ihop till en enda bricka och talen läggs ihop.']], 'erlang-eldap': ['Erlang/OTP LDAP-bibliotek', ['Eldap är en modul som tillhandahåller ett klient-API till Lightweight Directory Access Protocol (LDAP).']], 'libspreadsheet-parseexcel-perl': ['Perl-modul för att hämta information från Excel-kalkylblad', ['Spreadsheet::ParseExcel är en Perl-modul som gör det möjligt att extrahera information från Excel-kalkylblad. Den kan användas för att läsa information från en Excel 95–2003-fil. Den kan inte läsa information i det nyare XML-baserade XLSX-formatet. För det, se i stället Spreadsheet::XLSX (libspreadsheet-xlsx-perl).']], 'libgettextpo0': ['Bearbetning av PO-filer – delat bibliotek', ['Detta paket innehåller det delade biblioteket libgettextpo för att arbeta programmatiskt med GNU gettexts .po-filer.']]}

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
