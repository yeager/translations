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
EXPECTED_SOURCE = {'libreoffice-l10n-ru': '5340f0916cdc0d7b10a5f53c6ff87cde10620448de684c66dd26d7486d6af5c3', 'libqscintilla2-qt5-15': '529e9becde4f9c7ca75e63d24e18fc59f4d65f8ba0be9f01b00d70202cea9a8c', 'libqscintilla2-qt5-l10n': '6317aefd20fab7e2593d44e41cc24cbc9e4ee5d5d7e19d798088b2ca706fe1d1', 'python3-google-auth': 'e11d42393923c167672d95896d49e6bdd43f5d1bcd7cc7897828b688546b2032', 'sbuild': '6ee5e17d13b37bb0176fea5f44c84cd18c3184d3c19d552bb7a76dd349ba8693', 'libthai-dev': '63fde6640f3aa01d61cedbfa8165292dc9a5fd847df4326f905107ab401c4f7d', 'libshout3': 'cfec0bead6d049412029656fd345fe362b8a2aa0caba7286e39f61f3f9470b74'}  # gitleaks:allow - public source SHA256
TEXT = {'libreoffice-l10n-ru': ['kontorsprogramsvit – ryskt språkpaket', ['LibreOffice är en fullfjädrad kontorsprogramsvit som ger en nästan direkt ersättning för Microsoft(R) Office.', 'Detta paket innehåller lokaliseringen av LibreOffice till ryska. Det innehåller användargränssnittet, mallarna och funktionerna för autotext. Observera att inte allt detta finns för alla språk. Du kan byta språk i användargränssnittet med hjälp av systemet för språk- och regioninställningar (locales).', 'Stavningsordböcker, avstavningsmönster, synonymordböcker och hjälp ingår inte i detta paket. Vissa finns i separata paket (myspell-*, hyphen-*, mythes-*, libreoffice-help-*).', 'Om du bara vill kunna kontrollera stavningen med mera på andra språk kan du installera extra ordböcker, avstavningsmönster och synonymordböcker oberoende av språkpaketen.']], 'libqscintilla2-qt5-15': ['Qt5-portering av Scintillas komponent för redigering av källkod', ['QScintilla är en textredigerare för Qt5 med funktioner som är särskilt användbara när man skriver och felsöker källkod. Dessa omfattar stöd för syntaxmarkering, felindikatorer, kodkomplettering, anropstips och marginaler.', 'Formateringsmöjligheterna är friare än i många andra redigerare och medger proportionella typsnitt, fetstil och kursiv stil, flera förgrunds- och bakgrundsfärger samt flera typsnitt.']], 'libqscintilla2-qt5-l10n': ['Scintilla-komponent för källkodsredigering i Qt5 – översättningsfiler', ['QScintilla är en textredigerare för Qt5 med funktioner som är särskilt användbara när man skriver och felsöker källkod. Dessa omfattar stöd för syntaxmarkering, felindikatorer, kodkomplettering, anropstips och marginaler.', 'Detta paket innehåller översättningar för libqscintilla2.']], 'python3-google-auth': ['Googles autentiseringsbibliotek – Python 3.x', ['Detta bibliotek förenklar användningen av Googles olika autentiseringsmekanismer mellan servrar för åtkomst till Googles API:er.', 'Detta paket innehåller modulen för Python 3.x.']], 'sbuild': ['verktyg för att bygga Debians binärpaket från källkod', ['Programsviten sbuild (buildd och sbuild) används för att bygga binärpaket från källkodspaket. sbuild utför själva paketbygget.', 'sbuild använder chroot-miljöer för att bygga paket. De fungerar som virtuella, minimala operativsysteminstallationer avsedda för paketbyggen. Det innebär att flera miljöer kan användas för samtidiga byggen på samma datorer, exempelvis stable, testing, unstable och experimental. En chroot-miljö gör det möjligt att bygga paket i en ren och kontrollerad miljö. sbuild installerar bara de nödvändiga paketen och bygggrundpaketen (build-essential) samt paketets byggberoenden.']], 'libthai-dev': ['utvecklingsfiler för biblioteket med stöd för thailändska', ['LibThai är en samling rutiner för stöd för thailändska som ska underlätta för utvecklare att införliva språkstödet i sina program. Det innehåller viktiga thaispecifika funktioner, exempelvis ordgränsidentifiering, in- och utmatningsmetoder samt grundläggande stöd för tecken och strängar.', 'Detta paket innehåller utvecklingsbiblioteken och huvudfilerna som behövs för att utveckla program med LibThai-biblioteket.']], 'libshout3': ['bibliotek för sändning av strömmat MP3/Ogg Vorbis-ljud', ['Ett bibliotek för att kommunicera med och skicka data till ljudströmningsservrarna Icecast och Icecast 2. Det hanterar socketanslutningen och tidsstyrningen av dataöverföringen samt hindrar felaktiga data från att nå servern.']]}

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
