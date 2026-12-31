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
EXPECTED_SOURCE = {'lsp-plugins-lv2': 'cc674c09047d756f591ffd746540037ca86ad0bd00ca98f81e4cd6880e0d287b', 'bacula-fd': 'bf7870d78990e7a5b8fe25a1b7d855bdc0ed69ded667555d881b8c46d24249df', 'node-html5shiv': '04447f1ccdd8183b51368370ebff5f1cd4cda048ec78d5188419dc817ed3a217', 'python3-bottleneck': '8ef9842a6cf7e32c5c570492f6e2cce32fab3c0ad2c54b81dabcdcb2409f6a76', 'php-symfony-cache-contracts': '61dc1053aa171a7d377e119b0e208580b248efc4280de4ac264df3bd2c4c496b', 'fio': 'e3997cd85cce0fb3c222023e817d6744224bbc373cb4c44d4656a1912e3bfb42'}  # gitleaks:allow - public source SHA256
TEXT = {'lsp-plugins-lv2': ['LSP (Linux Studio Plugins) – ljudinsticksmoduler (LV2)', ['Linux Studio Plugins (LSP) tillhandahåller en samling ljudeffekter, syntar och ett urval ljudverktyg för musik- och ljudproduktion. Det tillhandahåller fristående JACK-klienter och är integrerat i insticksramverken LV2, CLAP, LADSPA, VST3 och VST2.', 'LSP tillhandahåller följande insticksmoduler:', 'Ljudeffekter: begränsare, dynamikprocessorer, expandrar, grindar, grafiska equalizers, impulssvar, impulssvarsreverb, kompressorer, flerbandskompressorer, parametriska equalizers, fasdetektor, flerbandskompressorer med sidokedja, begränsare med sidokedja, dynamikprocessorer med sidokedja, expandrar med sidokedja, grindar med sidokedja, kompressorer med sidokedja, slapback-fördröjningar, fördröjningskompensatorer och triggers.', 'Syntar: samplare och multisamplare.', 'Verktyg: latensmätare, oscillatorer, profilerare, spektrumanalysatorer och MIDI-triggers.', 'Detta paket tillhandahåller LV2-insticksmodulerna.']], 'bacula-fd': ['nätverksbaserad säkerhetskopiering – fildemon', ['Bacula är en uppsättning program för att hantera säkerhetskopiering, återställning och verifiering av data i ett nätverk med datorer av olika slag.', 'Fildemonen måste installeras på den dator som ska säkerhetskopieras. Den ansvarar för att tillhandahålla filattribut och data på begäran från Director samt för den filsystemberoende delen av återställningen.']], 'node-html5shiv': ['stöd för HTML5-avsnittselement i äldre webbläsare', ['Detta paket gör det möjligt att använda HTML5:s avsnittselement i äldre Internet Explorer och tillhandahåller grundläggande HTML5-stilformatering för Internet Explorer 6–9, Safari 4.x (och iPhone 3.x) samt Firefox 3.x.', 'Node.js är en händelsebaserad JavaScript-motor på serversidan.']], 'python3-bottleneck': ['snabba NumPy-matrisfunktioner skrivna i C (Python 3)', ['Bottleneck är en samling snabba NumPy-matrisfunktioner skrivna i C.', 'Endast matriser med datatyperna (dtype) int32, int64, float32 och float64 accelereras. Alla andra datatyper leder till anrop till långsammare funktioner utan acceleration.', 'Detta paket tillhandahåller modulerna för Python 3.']], 'php-symfony-cache-contracts': ['generella abstraktioner för cachelagring', ['Symfony Contracts kan användas för att bygga vidare på semantik som har visat sig användbar i Symfony-komponenterna och som redan har väl beprövade implementationer.', 'Symfony är ett PHP-ramverk, en uppsättning verktyg och en utvecklingsmetodik.']], 'fio': ['flexibelt verktyg för I/O-testning', ['fio är ett verktyg som startar ett antal trådar eller processer som utför en viss typ av I/O-åtgärd enligt användarens anvisningar. fio tar emot ett antal globala parametrar som ärvs av varje tråd, såvida inte andra parametrar anges för tråden och åsidosätter inställningen. Det vanliga sättet att använda fio är att skriva en jobbfilsbeskrivning som motsvarar den I/O-belastning man vill simulera.', 'Detta paket innehåller kommandoradsversionen av fio och alla ytterligare kommandoradsverktyg. Paketet fio-examples innehåller exempel på jobbfiler.']]}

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
