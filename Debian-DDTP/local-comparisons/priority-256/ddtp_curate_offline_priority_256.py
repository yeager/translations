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
EXPECTED_SOURCE = {'libemail-sender-perl': 'b75caf06a67de8fbc1e72e5708020a5c548abdbff54193636c0df891e6529f04', 'libarchive-tools': '1e727234117b874aa904cece660a3faf48a8eef0c2a5f1567b8782e6a8995d6a', 'incus-agent': 'c735137b3ab752dd6fa56c45ef17d92141c2dd8b65505e180fdbe49a74f48949', 'lighttpd-mod-openssl': 'ccff8072d6cfe5129cd2b5c8d658d0b2cbcbc05c4c021040194c9b58e49f3c8c', 'libbcpkix-java': '4eb14bbdc8ac6406b31e0a7729f5d52683a592794c6bd9bda99569e1bdacdd68', 'geoipupdate': '0e1f508307813854b8fef7866a91526bd582b7bee072322bcf1d94c8aae06ffd'}  # gitleaks:allow (public source SHA-256 hashes)
TEXT = {'libemail-sender-perl': ['Perl-modul för att skicka e-post', ['Email::Sender är en Perl-modul som tillhandahåller ett gränssnitt för att skicka e-post via många bakändar, däribland sendmail och SMTP, eller genom att leverera direkt till en mbox-fil.', 'Email::Sender ersätter det gamla och ibland problematiska biblioteket Email::Send (se libemail-send-perl), som fungerade bra för mycket enkla e-postuppgifter men av flera skäl inte lämpade sig för mer krävande användning.']], 'libarchive-tools': ['FreeBSD-implementationer av ”tar” och ”cpio” samt andra arkivverktyg', ['Detta paket innehåller flera kommandoradsverktyg baserade på biblioteket libarchive.', 'Programmet bsdtar är det systemverktyg för ”tar” som används som standard i FreeBSD. bsdtar använder libarchive som bakände för allt arbete med att läsa och skriva arkiv i olika format.', 'Programmet bsdcpio är det systemverktyg för ”cpio” som används som standard i FreeBSD. bsdcpio använder libarchive som bakände för allt arbete med att läsa och skriva arkiv i olika format.', 'Programmet bsdcat läser arkiverade data från filer eller standardindata och använder libarchive för att dekomprimera dem till standardutdata. Det kan användas för att visa innehållet i arkiv eller för att skicka det vidare till andra verktyg för ytterligare bearbetning.']], 'incus-agent': ['Gästagent för virtuella maskiner i Incus', ['Incus är en modern hanterare för systemcontainrar, programcontainrar och virtuella maskiner. Den tillhandahåller en molnliknande miljö där instanser skapas från färdiga avbilder eller från valfritt Docker- (OCI-)register och erbjuder många funktioner, däribland möjligheten att sammanföra servrar i kluster utan avbrott.', 'Den stöder flera olika lokala och fjärrbaserade lagringsalternativ, traditionell eller helt distribuerad nätverkshantering och erbjuder de flesta vanliga molnfunktioner, däribland ett fullständigt REST-API och integration med vanliga verktyg som Ansible, Terraform/OpenTofu, Packer och Kubernetes Cluster API.', 'Detta paket tillhandahåller en agent som körs inuti virtuella Incus-maskiner. Gästoperativsystem som för närvarande stöds omfattar Linux, FreeBSD, macOS, NetBSD och Windows.', 'Det måste installeras på Incus-värden om du vill kunna lägga in agenten när en virtuell maskin skapas.']], 'lighttpd-mod-openssl': ['TLS-stöd för lighttpd via OpenSSL-modulen', ['Detta paket innehåller OpenSSL-modulen för lighttpd. Med denna modul går det att betjäna https://-adresser.']], 'libbcpkix-java': ['Bouncy Castle Java-API för PKIX, CMS, EAC, TSP, PKCS, OCSP, CMP och CRMF', ['Paketet Bouncy Castle Crypto är en Java-implementation av kryptografiska algoritmer.', 'Detta paket innehåller generatorer och processorer för PKIX, CMS, EAC, TSP, PKCS, OCSP, CMP och CRMF.']], 'geoipupdate': ['Uppdateringar av MaxMinds GeoIP/GeoIP2-databaser', ['Programmet GeoIP Update utför automatiska uppdateringar av binärdatabaserna GeoIP2 och GeoLite2 från MaxMind. Det kan röra sig om MaxMinds betalprodukter eller deras mindre exakta GeoLite-varianter, som tillhandahålls utan kostnad.']]}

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
