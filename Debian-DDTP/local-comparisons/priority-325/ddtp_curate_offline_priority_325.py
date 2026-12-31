#!/usr/bin/env python3
"""Correct five source-compared drafts, then run all local QA tools."""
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
EXPECTED_SOURCE = {'libhash-merge-perl': 'c44c5f33cc668bc104a28562f26fe123bd784a69acc16f41eb8d8eb2876b7261', 'opendmarc': 'faab51b9086e4d192f4f5067a7a36d44519984900a7159cc40a6f0ca01a52cc5', 'libkf6textautogeneratetextmcpprotocolcore1': '736004b2eadbefcb35f77696121f42baa5f9477bb2f9198ebf4464b249329bd6'}
TEXT = {'libhash-merge-perl': ['Perl-modul för att slå ihop hashstrukturer med godtyckligt djup', ['Hash::Merge slår ihop två hashstrukturer med godtyckligt djup till en enda. På varje nivå lägger den till nyckel-värde-par utan konflikter från den ena strukturen till den andra och följer särskilda regler när värden för samma nyckel står i konflikt, enligt beskrivningen nedan. Hashstrukturen följs rekursivt så att djupt nästlade hashstrukturer på samma nivå slås ihop när deras överordnade strukturer slås ihop. Observera att metoden hanterar självrefererande hashstrukturer och rekursiva referenser dåligt.', 'Värden i hashstrukturer betraktas antingen som ARRAY-referenser, HASH-referenser eller som SCALAR-värden. Som standard klonas data som skickas till sammanslagningsfunktionen med modulen Clone. Vid behov kan detta beteende ändras så att så många av originalvärdena som möjligt används. Se set_clone_behavior.']], 'opendmarc': ['DMARC-milter för meddelandeautentisering, rapportering och överensstämmelse', ['Domain-based Message Authentication, Reporting and Conformance (DMARC) bygger vidare på tekniker som DomainKeys Identified Mail (DKIM) och Sender Policy Framework (SPF) för att skapa en infrastruktur som tillämpar policyer för domännamn som är synliga för slutanvändare. Det skapar också ett ramverk för återkoppling som gör det möjligt att identifiera och spåra bedräglig användning av domännamn i e-post.', 'Det erbjuder följande nya funktioner:', 'En bindning mellan domännamnet i fältet From: i ett meddelande och ett eller båda domännamnen som verifierats av DKIM och SPF.', 'Möjlighet att begära att mottagare tillämpar en strikt policy för meddelandeautentisering som publicerats av avsändaren samt omfattande rapportering, både för forensisk analys och i sammanställd form, om misstänkta meddelanden.', 'Detta paket innehåller e-postfiltret OpenDMARC (Milter) för anslutning till Milter-kompatibla MTA:er. Det stöder både avvisning av meddelanden och rapportering av DMARC-fel.']], 'libkf6textautogeneratetextmcpprotocolcore1': ['KDE:s texttillägg – bibliotek för textgenerering (MCP-protokollkärna)', ['KTextAddons är en samling bibliotek med texttillägg som utvecklas av KDE-communityn.', 'Biblioteken erbjuder bland annat automatisk korrigering, talsyntes, grammatikkontroll, textöversättning och stöd för uttryckssymboler.', 'Detta paket tillhandahåller MCP-protokollkärnan för biblioteket för automatisk textgenerering.']]}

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
