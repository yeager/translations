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
EXPECTED_SOURCE = {'python3-pytest-cov': 'bf7dbd8f06075e4e18f6c7a6ac30908485e30abfc319c74f42ded991f8a2f131', 'python3-xapian': '30b0a320f9ec3adcd52d76df4d04c649e25d75213e7a7dfb12fc3e2d2e0ab2fa', 'gdebi': '662cc85a47f904f9146ede9f81fa85e2c19292219bdbaeb1e356a6042afbe56c', 'libsass1': 'a36b777b2a64860da4fe193d60c04921be563d3f0c8067d48d0e24373effdc0a', 'libpod-constants-perl': 'b3b2c3362d408ffe519bdf817b4819c7ff0980a5481443eeda31f2b4f92a4298', 'python3-llvmlite': '0f486dfc1f15fe88eec4a0f47db113af63ce945e8a00f8ffd60e878384f9e7a0', 'libstring-copyright-perl': '2d4b443a047b66fb08b7b490a2049d6bb727551bfa6b83f57bbebd79f3d1ec18', 'mate-user-share': '154cef579fdc0c81697a563a297193495204312f0aabff1768b04ba7683b8a19', 'libmirisdr4': '48fa0ebbd75787e4051e44e91dafa6fbc8c4576d270faa262163dec251f2c6cd', 'libgraphite2-dev': '25f0d320af86a73866a1439ae7e8ecfd472f2681b9f7ce2cd260e52051427dc1'}  # gitleaks:allow (public source SHA-256 hashes)
TEXT = {'python3-pytest-cov': ['pytest-insticksmodul för täckningsrapporter för Python 3', ['Denna pytest-insticksmodul skapar täckningsrapporter. Den stöder både centraliserad och distribuerad testning på flera värdar. Den kan köra parallella tester på olika plattformar, arkitekturer och Python-versioner. Den stöder täckningsmätning av underprocesser och kan skapa rapporter i text, HTML, XML och som kommenterad källkod.']], 'python3-xapian': ['Gränssnitt till sökmotorn Xapian för Python 3', ['Detta paket tillhandahåller Xapian-bindningar för Python 3.', 'Sökbiblioteket Xapian är en mycket anpassningsbar verktygslåda som låter utvecklare lägga till avancerad indexering och sökning i sina egna program. Det implementerar den probabilistiska modellen för informationsåtervinning och tillhandahåller funktioner för rangordnade fritextsökningar, relevansåterkoppling, frassökning, boolesk sökning, stamning samt samtidig uppdatering och sökning. Det är mycket skalbart och kan arbeta med samlingar som innehåller hundratals miljoner dokument.', 'Python-bindningarna till Xapian ger tillgång till Xapian-biblioteket från programspråket Python och möjliggör både indexering och informationsåtervinning.']], 'gdebi': ['Enkelt verktyg för att visa och installera deb-filer – GNOME-gränssnitt', ['gdebi låter dig installera lokala deb-paket och löser och installerar deras beroenden, precis som apt.', 'Paketet granskas också med lintian före installationen och det går att undersöka paketens control- och data-delar.', 'Detta paket innehåller det grafiska användargränssnittet.']], 'libsass1': ['C/C++-portning av Sass CSS-förkompilator', ['Sass är ett förprocessorspråk för CSS. Det gör det möjligt att skriva renare stilmallar och underlättar samarbete kring CSS.', 'LibSass är en C/C++-portning av Sass-motorn. Målet är att vara enkel, snabb och lätt att integrera.']], 'libpod-constants-perl': ['Modul för att inkludera konstanter från POD', ['Modulen låter dig ange vilka konstanter som ska dokumenteras i din POD och hämta ut dem vid körning på ett ganska godtyckligt sätt.', 'Pod::Constants använder Pod::Parser för att tolka källfilen. Det måste öppna källfilen som det anropas från och gör det direkt, antingen genom att slå upp den i %INC eller genom att anta att den är $0 om anroparen är ”main” (eller om det inte kan hitta %INC{caller()}).']], 'python3-llvmlite': ['LLVM-bindningar för Python 3 för att skriva JIT-kompilatorer', ['llvmlite använder LLVM-biblioteket för just-in-time-kompilering av Python-kod till inbyggda maskininstruktioner under körning. I stället för att exponera stora delar av LLVM:s C++-API för direkta anrop till LLVM-biblioteket använder llvmlite en lättviktig flerskiktsmetod.', 'Detta paket innehåller modulerna och bindningarna för Python 3.']], 'libstring-copyright-perl': ['Representation av textbaserade upphovsrättsangivelser', ['String::Copyright tolkar vanliga former av upphovsrättsangivelser och serialiserar dem i normaliserat format.']], 'mate-user-share': ['Publik fildelning på användarnivå via WebDAV', ['MATE user share är ett litet verktyg som sammanför olika projekt med fri programvara för att göra fildelning på användarnivå lätt att använda.', 'Programmet är avsett att köras i bakgrunden när användaren är inloggad. När fildelning aktiveras startas en WebDAV-server som delar mappen $HOME/Public. Delningen annonseras sedan till alla datorer i det lokala nätverket med mDNS/rendezvous så att den visas under nätverksplatsen i GNOME.', 'Dav-servern som används är Apache, så den behöver vara installerad. Avahi eller Howl används för mDNS-stöd, så något av dem måste vara installerat och mDNSResolver måste köras.']], 'libmirisdr4': ['Stöd för programvarudefinierad radio för Mirics-maskinvara (bibliotek)', ['Programvara för SDR-plattformen Mirics MSi2500 + MSi001.', 'Maskinvarudelen av MiriSDR för över information från en antennkontakt till en USB-kontakt.', 'Detta paket innehåller programvaran som styr USB-maskinvaran och ett API för att överföra data till program för programvarudefinierad radio på värddatorn.', 'Detta paket innehåller det delade biblioteket.']], 'libgraphite2-dev': ['Utvecklingsfiler för libgraphite2', ['Graphite är ett system som kan användas för att skapa och använda ”smarta typsnitt” som kan visa skriftsystem med olika komplexa beteenden, såsom kontextberoende teckenformning, ligaturer, omordning, delade glyfer, dubbelriktad text, staplade diakritiska tecken och komplex placering.', 'Biblioteket utformades och utvecklades av NRSI (Non-Roman Script Initiative) inom SIL International (www.sil.org) som ett komplement till andra tekniker för rendering av smarta typsnitt med begränsade möjligheter till praktisk lokal utökning. Syftet är att hjälpa ett mycket stort antal ”minoritetsspråksgemenskaper” att lokalt utöka komplexa skriftbeteenden.', 'Renderingsmotorns beteende för ett visst skriftsystem anges genom extra tabeller som läggs till i ett TrueType-typsnitt. Dessa tabeller skapas genom att en GDL-källfil (Graphite Description Language) kompileras till ett typsnitt med grcompiler.', 'Detta paket innehåller utvecklingsbiblioteken för libgraphite2.']]}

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
