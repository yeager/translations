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
EXPECTED_SOURCE = {'libpackage-stash-xs-perl': '30542368effdfa778e3f6fc4847e5a458f2f9ae2331812cd5838f497f26c8814', 'libwildmidi2': '31796bdbdbcf87369299cf5af29ac9cc1ab69fb992b7d7c41f3474e906a15fcf', 'libhsa-runtime64-1': '23616064b02b22075a350a294ceeac3efe2500c49f5005219b07200f0275526e', 'xdelta3': 'b0aac337e9034503da3972e14b4bcc267863642a52dc5bc16f5a89e414b42649', 'libole-storage-lite-perl': '9bd14d658a8e82cd4797f7162a2d2eef442f3fa8722df7b843c2832441ff8d4d', 'fuse-overlayfs': '8db28119e786db6904175d156abf4ce6bd89c7a9d29d1b2477db94e19e23f498', 'libdatetime-format-builder-perl': 'c90131e0d8fb66ba6db4eeb2d912eeb67cfe8697e74b7ec433921cb14f519d6c', 'libmatroska7': '234090ef6357de3e41191c00188cc459a054494d970453f3b7d3bad33deb6967'}
TEXT = {'libpackage-stash-xs-perl': ['Perl-modul med rutiner för hantering av symboltabeller (XS-version)', ['Det är ibland nödvändigt att manipulera symboltabeller i Perl, men det är mycket krångligt och lätt att göra fel. Package::Stash döljer allt detta bakom ett enkelt API.', 'Package::Stash::XS tillhandahåller den snabbare och mer korrekta XS-implementeringen.']], 'libwildmidi2': ['Bibliotek för MIDI-uppspelning i programvara', ['Ett bibliotek för MIDI-strömning som är utformat för att bearbeta en MIDI-fil med hjälp av ljudpatchar och strömma resultatet som stereoljuddata genom en buffert som ett externt program sedan kan bearbeta vidare.']], 'libhsa-runtime64-1': ['HSA-körningsmiljö och API för ROCm', ['Det här biblioteket tillhandahåller API-gränssnitt i användarläge som värdapplikationer behöver för att starta beräkningskärnor på tillgängliga HSA ROCm-kärnagenter.']], 'xdelta3': ['Jämförelseverktyg för binära filer', ['Xdelta3 är en uppsättning verktyg som beräknar skillnader mellan binära filer. Dessa skillnader (deltafiler) liknar utdata från programmet ”diff” och kan användas för att lagra och överföra enbart skillnaderna mellan filer. De deltafiler som Xdelta3 hanterar lagras i formatet RFC 3284 (VCDIFF).']], 'libole-storage-lite-perl': ['Enkel klass för gränssnitt till OLE-dokument', ['OLE::Storage_Lite är en Perl-modul som gör det möjligt att läsa och skriva OLE-strukturerade filer. OLE (Object Linking and Embedding) är Microsofts ramverk för en teknik för sammansatta dokument som används i hela Office-produktfamiljen.', 'Den här modulen tillhandahåller OLE-funktionaliteten för Spreadsheet::ParseExcel (se libspreadsheet-parseexcel-perl), som kan användas för att extrahera data från Excel-kalkylblad.']], 'fuse-overlayfs': ['Implementering av overlay+shiftfs i FUSE för containrar utan root-behörighet', ['Det här paketet tillhandahåller en overlayfs-implementering i FUSE så att den kan användas sedan Linux 4.18 av användare utan särskilda behörigheter i en användarnamnrymd.']], 'libdatetime-format-builder-perl': ['Modul för att skapa DateTime-parsrar', ['DateTime::Format::Builder skapar DateTime-parsrar. Många strängformat för datum och tid är enkla och kräver bara ett grundläggande reguljärt uttryck för att extrahera relevant information. Builder erbjuder ett enkelt sätt att göra detta utan att behöva skriva mängder av strukturell kod.', 'Builder tillhandahåller ett antal metoder som du aldrig eller åtminstone sällan kommer att behöva. De finns främst för att göra modulens inre tillgängligt för underklasser eller för tillfällen då du behöver göra något lite ovanligt.']], 'libmatroska7': ['Utbyggbart öppet standardformat för ljud- och videobehållare (delat bibliotek)', ['Matroska har som mål att en dag bli standarden för multimediebehållarformat. Det bygger på EBML (Extensible Binary Meta Language), en sorts binär version av XML. På så sätt får man stora fördelar när det gäller framtida möjligheter att utöka formatet utan att bryta filstödet i äldre parsrar.', 'Det här paketet innehåller det delade bibliotek som behövs för att köra program som använder libmatroska.']]}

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
