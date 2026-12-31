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
EXPECTED_SOURCE = {'libkf6mime-data': '4dc974d6a03354c360952427b56ee5b0ec511209d057c766fa60551418925248', 'libdatrie-dev': '64e2900ce2ba2e913cfd7af56e91152ef84c2aedbc694d816c6723fc20725f43', 'libharfbuzz-cairo0': 'b4b806475816b5a743d115c632dee3fbaeee3fd6b47df71fa78200daa6da3a1b', 'python3-rencode': '83128384af529e6708619a5d0851e2daf7b29c89d9becf15aab408e7f83055f7', 'android-libcutils': '5f190401e4ba6a1b9e448345df5ee7af9ed3ef3a2b2a2c86e78479c637280786', 'fonts-dejavu': '522b98ea12e9130d7c06b9296eea66855cb4571829ef292089557148975434c3', 'libucx0': '1b0bd9de0b530f43710ba4fe847be2183f9ecd4d4ecf09b1368ea669c646025b'}  # gitleaks:allow - public source SHA256
TEXT = {'libkf6mime-data': ['bibliotek för hantering av e-post och diskussionsgruppsinlägg – datafiler', ['KMime är ett bibliotek för att hantera e-postmeddelanden och artiklar i diskussionsgrupper. Båda bygger på samma standard som kallas MIME, en förkortning av Multipurpose Internet Mail Extensions.', 'KMimes huvuduppgift är att tolka, ändra och sammanställa meddelanden i minnet. Transport och lagring av meddelanden hanteras av andra bibliotek, exempelvis mailtransport eller KIMAP.', 'Detta paket innehåller de arkitekturoberoende datafilerna för KMime.']], 'libdatrie-dev': ['utvecklingsfiler för biblioteket för dubbelmatristräd', ['Ett trie är en sorts digitalt sökträd, en effektiv indexeringsmetod där söktiden är oberoende av databasens storlek. Söktiden är O(m), där m är söksträngens längd. Ett trie är ungefär lika effektivt som hashning och ger dessutom flexibilitet vid stegvis matchning och ändring av nycklarnas stavning. Det lämpar sig därför väl för lexikala analysatorer och stavningsordböcker.', 'Detta bibliotek implementerar en dubbelmatrisstruktur för att representera trie-träd enligt Junichi Aoes förslag. Detaljer om implementationen finns på https://linux.thai.net/~thep/datrie/datrie.html', 'Detta paket innehåller utvecklingsbiblioteken, huvudfilerna och manualsidorna som behövs för att utveckla program med datrie-biblioteket.']], 'libharfbuzz-cairo0': ['Cairo-bakände för OpenType-textformatering', ['HarfBuzz implementerar OpenType Layout-motorn, även kallad layoutmotorn, och den skriftspecifika logiken, även kallad textformateringsmotorn.', 'Detta paket innehåller Cairo-bakänden.']], 'python3-rencode': ['Python-bibliotek för kodning liknande bittorrents bencode (Python 3)', ['För komplexa, heterogena datastrukturer med många små element tar r-kodningar betydligt mindre plats än b-kodningar. Denna version av rencode är helt omskriven i Cython för att öka prestandan jämfört med modulen skriven i ren Python av Petru Paler, Connelly Barnes med flera.', 'Detta paket är för Python 3.']], 'android-libcutils': ['bibliotek med Android-verktygsfunktioner för C', ['Detta bibliotek tillhandahåller gemensamma funktioner för Android-relaterade verktyg.', 'Biblioteket används för närvarande endast av Android SDK.']], 'fonts-dejavu': ['metapaket som installerar fonts-dejavu-core, -mono och -extra', ['DejaVu tillhandahåller en utökad version av typsnittsfamiljen Vera med målet att ge god kvalitet och bredare Unicode-täckning samtidigt som Veras ursprungliga stil bevaras. DejaVu arbetar för närvarande mot överensstämmelse med de europeiska flerspråksstandarderna MES-1 och MES-2 för Unicode-täckning. DejaVu-typsnitten finns i varianter med seriffer, utan seriffer och med fast teckenbredd.', 'Använd detta paket om du vill ha alla DejaVu-varianter.', 'DejaVu-typsnitten är avsedda för enheter med låg upplösning, främst bildskärmar, men kan även användas för utskrift.']], 'libucx0': ['bibliotek för Unified Communication X', ['Unified Communication X (UCX) tillhandahåller ett optimerat kommunikationslager för meddelandeöverföring (MPI), PGAS/OpenSHMEM-bibliotek och RPC- eller datacentrerade program. UCX använder höghastighetsnätverk för kommunikation mellan noder och mekanismer för delat minne för effektiv kommunikation inom noder. Detta paket tillhandahåller de delade biblioteken för UCX.']]}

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
