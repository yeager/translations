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
EXPECTED_SOURCE = {'gir1.2-camel-1.2': '09a268e75979103503f03b722aded45c75820ac0ec4cfab4bc1cb2b7c834edff', 'libregexp-pattern-license-perl': 'f4e299184486cb2a396aff03682359bc5b0d47b886f878dc9e9932e9a41b213a', 'gir1.2-edataserver-1.2': 'f2a191f15cfda7db6661fc196f9b82b723faaa2dda62249b8f62c6f255f012aa', 'libsdl-net1.2': '108a96824e822e8fa1118f6dc1e58ae46a00dc018c802c86d13bc50d41f98ea0', 'multitail': 'c1f078176762d43f5f4057a61f292700462191fd0f25e897f842f186d8e31a92', 'yapf3': 'd47c162b00043adbaeb4bdf9b1b0dc522dbbb68f8beef1e93fc41402900d2339', 'python3-rfc3986-validator': 'e0f7d7c68a0d3cdace31c8d2cd48d207ea83d900d3ddb6354781e391fd260a78', 'libdvbpsi10': '31969adfa803b113cb45b29b24e2d0b111a1a97004eaed4c4cb78f045a0bd971', 'libopusenc0': '0ad468c9be35b0736bc9eedc8bff9db16bd87bb8c8416e731823b8b690dfc394', 'libexttextcat-2.0-1': '101ed1d9396ee75f3bb1c98aca5653523d82e1fc1bc54f41c795be4fb514a981', 'python3-inflection': '07c33d8a8241b90cdd931ec96faa18d0f212b604b280286d88489d6d3ec202a1'}  # gitleaks:allow (public source hashes)
TEXT = {'gir1.2-camel-1.2': ['GObject-introspektion för Camel-biblioteket', ['Camel är ett generellt meddelandebibliotek. Det stöder standardsystemet för att ta emot och skicka meddelanden. Det är meddelandebakänden för Evolution.', 'Evolution är den integrerade sviten för e-post, kalender, uppgifter och adressbok från Novell, Inc.', 'Detta paket innehåller introspektionsdata för biblioteket libcamel. De kan användas av paket som använder GIRepository-formatet för att generera dynamiska bindningar.']], 'libregexp-pattern-license-perl': ['Reguljära uttryck för programvarulicenser', ['Regexp::Pattern::License tillhandahåller en hash med mönster för reguljära uttryck som rör programvarulicenser.', 'Regexp::Pattern är en konvention för att organisera återanvändbara mönster för reguljära uttryck.']], 'gir1.2-edataserver-1.2': ['GObject-introspektion för EDataServer-biblioteket', ['Dataservern, kallad ”Evolution Data Server”, ansvarar för att hantera kalender- och adressboksinformation.', 'Detta paket innehåller introspektionsdata för biblioteket libedataserver. De kan användas av paket som använder GIRepository-formatet för att generera dynamiska bindningar.']], 'libsdl-net1.2': ['Nätverksbibliotek för Simple DirectMedia Layer 1.2', ['Detta är ett litet plattformsoberoende nätverksbibliotek på låg nivå som kan användas med biblioteket Simple DirectMedia Layer.', 'Detta paket innehåller det delade biblioteket.']], 'multitail': ['Visa flera loggfiler i fönster på konsolen', ['multitail låter dig visa en eller flera filer på samma sätt som det ursprungliga programmet tail.', 'Skillnaden är att programmet skapar flera fönster på konsolen (med ncurses). Det kan också använda färger när loggfilerna visas, så att det går snabbare att se vilka rader som är viktiga.', 'Det är optimerat för terminalsessioner över långsamma förbindelser.']], 'yapf3': ['Formaterare för Python-kod i olika stilar (Python 3)', ['Yapf är ett verktyg som formaterar om kod enligt stilguiden på bästa sätt. Det ägnar sig både åt lintfel och åt Python-kodens stilistiska utformning. Idén liknar den bakom verktyget ”gofmt” för språket Go. Detta paket installerar verktyget för Python 3.', 'Detta paket tillhandahåller kommandoradsgränssnittet.']], 'python3-rfc3986-validator': ['Validerare för RFC 3986 (Python-bibliotek)', ['Detta paket tillhandahåller en validerare som avgör om URI:er överensstämmer med specifikationen från Internet Engineering Task Force (IETF), RFC 3986.']], 'libdvbpsi10': ['Bibliotek för avkodning och generering av MPEG TS- och DVB PSI-tabeller', ['libdvbpsi är ett enkelt bibliotek för avkodning och generering av MPEG TS- och DVB PSI-tabeller.', 'Detta paket innehåller körningsbiblioteket libdvbpsi.']], 'libopusenc0': ['API på hög nivå för kodning av Opus-ljudströmmar (bibliotek)', ['libopusenc tillhandahåller ett praktiskt API på hög nivå för att skapa .opus-filer eller strömma Ogg Opus-data. Det är implementerat som ett lager ovanpå Xiph.Orgs referensbibliotek libopus.', 'Detta paket tillhandahåller körningsbiblioteket libopusenc.']], 'libexttextcat-2.0-1': ['Bibliotek för språkidentifiering', ['Libexttextcat är ett bibliotek med funktioner som implementerar klassificeringstekniken som Cavnar och Trenkle beskriver i ”N-Gram-Based Text Categorization”. Det utvecklades främst för att gissa språk, en uppgift som det är känt för att utföra med nästan fullständig träffsäkerhet.']], 'python3-inflection': ['Portering av Ruby on Rails inflector (Python 3)', ['Inflection är ett bibliotek för strängomvandling. Det omvandlar engelska ord mellan singular och plural och omvandlar strängar från CamelCase till strängar med understreck.', 'Detta paket innehåller modulen för Python 3.']]}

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
