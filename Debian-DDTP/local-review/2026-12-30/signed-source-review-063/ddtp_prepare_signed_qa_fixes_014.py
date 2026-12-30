#!/usr/bin/env python3
"""Correct high-priority signed Swedish descriptions after source comparison."""
import hashlib,json,time
from pathlib import Path
from ddtp_queue_correct_worker import sha,candidate_sha
from ddtp_autonomous_intake import write_json
from ddtp_send_parallel import validate
from ddtp_structure_gate import structure_issues
from ddtp_surface_language import issues
from ddtp_content_scope import requires_scope_review
from ddtp_local_translate import RISK
ROOT=Path(__file__).resolve().parent
TEXT={
 'cron':('Demon för schemaläggning av processer',
  ' Bakgrundsprocessen cron kör angivna program vid bestämda tider, till\n'
  ' exempel varje minut, dag, vecka eller månad, enligt en crontab. Som\n'
  ' standard kan användare också skapa egna crontab-filer för att köra\n'
  ' processer i sitt namn.\n .\n'
  ' Kommandonas utdata skickas vanligen med e-post till systemadministratören\n'
  ' eller den berörda användaren. Du bör därför installera ett e-postsystem\n'
  ' för att kunna ta emot meddelandena.\n .\n'
  ' Paketet cron innehåller inga uppgifter för systemunderhåll. Grundläggande\n'
  ' återkommande underhållsuppgifter finns i andra paket, till exempel\n'
  ' checksecurity.'),
 'base-passwd':('Debians grundsystem – huvudfiler för lösenord och grupper',
  ' Detta är de auktoritativa originalen till användardatabasfilerna\n'
  ' (/etc/passwd och /etc/group), med de användar- och grupp-ID:n som Debian\n'
  ' har tilldelat. Verktyget update-passwd ser till att systemets databaser\n'
  ' hålls synkroniserade med dessa original.'),
 'gzip':('GNU:s komprimeringsverktyg',
  ' Detta paket tillhandahåller GNU:s standardverktyg för filkomprimering,\n'
  ' som också är Debians vanliga komprimeringsverktyg. De arbetar vanligen\n'
  " med filer vars namn slutar på '.gz', men kan även dekomprimera filer\n"
  " som slutar på '.Z' och har skapats med 'compress'."),
 'groff-base':('GNU troff för textformatering – grundsystemets komponenter',
  ' Detta paket innehåller de traditionella UN*X-verktygen för textformatering\n'
  ' troff, nroff, tbl, eqn och pic. Dessa verktyg är tillsammans med paketet\n'
  ' man-db nödvändiga för att visa manualsidor online.\n .\n'
  ' groff-base är ett nedskalat paket med de komponenter som behövs för att\n'
  ' läsa manualsidor i ASCII, Latin-1 och UTF-8, samt PostScript-enheten\n'
  " (groffs standard). Användare som vill ha en fullständig groff-installation\n"
  ' med den vanliga uppsättningen enheter, typsnitt, makron och dokumentation\n'
  ' bör installera paketet groff.'),
 'libk5crypto3':('MIT Kerberos körtidsbibliotek – kryptografibibliotek',
  ' Kerberos är ett system för att autentisera användare och tjänster i ett\n'
  ' nätverk. Kerberos är en betrodd tredjepartstjänst. Det innebär att det\n'
  ' finns en tredje part, Kerberos-servern, som alla entiteter i nätverket\n'
  ' litar på. Dessa är användare och tjänster, som vanligen kallas principaler.\n'
  ' .\n Detta är MIT:s referensimplementation av Kerberos V5.\n .\n'
  ' Detta paket innehåller kryptografibiblioteken för körning som används av\n'
  ' program och Kerberos-klienter.'),
}

def main():
 status=json.loads((ROOT/'DDTP-signed-qa-status.json').read_text());release=status['release_sha256']
 inv=ROOT/'.ddtp-signed-qa'/release/'DDTP-signed-qa-inventory-000.json'
 raw=inv.read_bytes(); report=json.loads(inv.with_name(inv.stem+'-alla-granskningar.json').read_text())
 assert report['batch_sha256']==hashlib.sha256(raw).hexdigest()
 rows={r['package']:r for r in json.loads(raw)}
 history=[json.loads(s) for s in (ROOT/'DDTP-signed-semantic-checks.jsonl').read_text().splitlines()]
 findings={r['package']:r for r in history if r['release_sha256']==release}
 out=[]
 for name,(short,long) in TEXT.items():
  old=rows[name];f=findings[name]
  assert f['status']=='needs_check' and f['candidate_sha256']==candidate_sha(old)
  assert f['source_sha256']==sha(old['original_short'],old['original_long'])
  assert not requires_scope_review(old['original_short'],old['original_long'])
  assert not RISK.search(old['original_short']+' '+old['original_long'])
  fixed=dict(old,candidate_short=short,candidate_long=long,signed_previous_sha256=candidate_sha(old),
    previous_sha256=candidate_sha(old),signed_inventory=inv.name,
    signed_inventory_sha256=hashlib.sha256(raw).hexdigest(),release_sha256=release,
    advisory_only=True,language_checked=True,second_pass_checked=False,
    review_note='Assistant source comparison corrected terminology and preserved the original technical details.')
  validate(fixed)
  assert not structure_issues(old['original_long'],long) and not issues(fixed)
  assert candidate_sha(fixed)!=candidate_sha(old)
  out.append(fixed)
 output=ROOT/'DDTP-signed-qa-fixes-014.json'
 if output.exists():raise ValueError('Output exists')
 write_json(output,out)
 old=rows['libkrb5support0'];f=findings['libkrb5support0']
 assert f['status']=='needs_check' and f['candidate_sha256']==candidate_sha(old)
 decision=dict(package=old['package'],release_sha256=release,source_sha256=old['source_sha256'],
  candidate_sha256=candidate_sha(old),status='source_equivalent',method='assistant_source_comparison',
  note='The Swedish text explicitly identifies the trusted third party as the Kerberos server, trusted by users and services.',
  timestamp=time.time())
 with (ROOT/'DDTP-signed-semantic-adjudications.jsonl').open('a') as f:
  f.write(json.dumps(decision,ensure_ascii=False)+'\n')
 print('Prepared',len(out),'corrections and one source adjudication')
if __name__=='__main__':main()
