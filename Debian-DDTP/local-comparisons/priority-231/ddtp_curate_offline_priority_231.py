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
EXPECTED_SOURCE = {'libnet-cidr-lite-perl': '61c2cdd6a3b41850da354c57ad41d99f5bdf62df39f03da0028960db72a41e3d', 'libtemplate-perl': '32792e4ffea8d0807cb1b0966c539d0e1582c87f2f5b90e66a8be3e51cec61bc', 'rabbitmq-server': '7f394fdca339ac19064c07f0e61a46beeac64a60054f0949499ed4c22564c1e3', 'logtail': '4054e4ae7e00b1515c69c6ec239109fa109b68f25f2f208770e79a286fc21b80', 'erlang-crypto': '1f781d8d2186dfe9c097b2cb2a8f91930029c0cd51a52584ddb36971cdad08c5', 'php-webmozart-assert': '5e56f6ff88f32e7337d3c4742479102289133268fb561bfadf1ac4c5e4ba5d36', 'libemail-simple-perl': 'c04eb47fefaa75165eb086303bf5be12d48d163d0ce8bc85241cff9e20aefc79', 'php-fig-http-message-util': '6725584c00473c41f944f6cf40e06820b7988db73bb9f4580b81fd3c0c2939e0'}
TEXT = {'libnet-cidr-lite-perl': ['Modul för att slå samman CIDR-adressintervall för IPv4 eller IPv6', ['Net::CIDR::Lite är ett snabbare alternativ till Net::CIDR när ett stort antal CIDR-adressintervall ska slås samman. Det fungerar för både IPv4- och IPv6-adresser.']], 'libtemplate-perl': ['Mallbearbetningssystemet Template Toolkit i Perl', ['Template Toolkit är ett snabbt, kraftfullt, flexibelt och lätt utbyggbart mallbearbetningssystem skrivet i Perl. Det lämpar sig särskilt väl för att skapa statiskt och dynamiskt webbinnehåll, men är inte begränsat till det. Det stöder alla standarddirektiv för mallar och många ytterligare funktioner, däribland utdatafiltrering, undantagshantering, makrodefinition, stöd för insticksobjekt, definition av mallmetadata och inbäddad Perl-kod.', 'Detta paket innehåller de körbara filerna ”tpage” och ”ttree”, som fungerar som enkla och kraftfulla verktyg för att skapa statiskt innehåll utan förkunskaper i Perl. Det innehåller också en omfattande uppsättning Perl-moduler som lämpar sig väl som mallsystem för dynamiskt skapat webbinnehåll.', 'Den utmärkta fristående batchbearbetningen gör det idealiskt för att generera innehåll som inte är webbaserat, däribland POD, LaTeX, PostScript och ren text, från källmallar.', 'Detta paket innehåller även Doug Steinwands snabba, direkt utbytbara ersättning för Template::Stash, skriven i Perl XS.']], 'rabbitmq-server': ['AMQP-server skriven i Erlang', ['RabbitMQ är en implementering av AMQP, den framväxande standarden för högpresterande meddelandehantering i företag. RabbitMQ-servern är en robust och skalbar implementering av en AMQP-meddelandeförmedlare.']], 'logtail': ['Identifiera nya rader som lagts till i slutet av loggfiler', ['Varje gång logtail och logtail2 körs på en fil skriver de ut rader som har lagts till sedan senaste körningen.', 'De kan användas av loggkontrollprogram, såsom logcheck, för att identifiera nya poster i loggfiler.', 'Detta paket innehåller både logtail och logtail2. Det senare lämpar sig bättre för loggfiler som kan roteras mellan körningar. Om logtail2 upptäcker att filens inode har ändrats försöker det med hjälp av anpassningsbara heuristiker hitta den fil som den roterades från. Om det hittar filen kan det hitta nya rader som lagts till i både den gamla och den nya filen.']], 'erlang-crypto': ['Kryptografimoduler för Erlang/OTP', ['Crypto-applikationen tillhandahåller funktioner för beräkning av meddelandedigestar samt för kryptering och dekryptering. Den använder OpenSSL för själva beräkningarna.']], 'php-webmozart-assert': ['Kontrollvillkor för metoders in- och utdata med tydliga felmeddelanden', ['Detta bibliotek innehåller effektiva kontrollvillkor för att testa metoders in- och utdata. Med dessa villkor kan man avsevärt minska mängden kod som krävs för att skriva en säker implementering.']], 'libemail-simple-perl': ['Modul för att analysera RFC 2822-huvuden och meddelandeformat', ['Email::Simple är det första resultatet av Perl Email Project, en reaktion mot komplexiteten och de allt fler felen i Mail::*-modulerna. Email::*-modulerna är däremot avsedda att vara enkla att använda och underhålla, avskalade, snabba och korrekta med minimala externa beroenden.']], 'php-fig-http-message-util': ['Verktygsklasser och konstanter för att underlätta användningen av PSR-7', ['Detta bibliotek innehåller verktygsklasser och konstanter som underlättar användningen av PSR-7. Det främsta syftet är att tillhandahålla konstanter för begärandemetoder, svarsstatuskoder och meddelanden samt eventuellt vanliga huvuden.']]}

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
