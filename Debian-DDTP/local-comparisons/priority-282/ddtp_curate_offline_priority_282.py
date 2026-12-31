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
EXPECTED_SOURCE = {'ccache': '5fc14b80c3e4d76288250207977710e99a3909fe0fee49dc547d0ab950debeb3', 'ceph-fuse': 'a537409e0defb1de091556b04c11ddeec62c9cc31b1db02e9f60bb0113012041', 'pim-sieve-editor': 'd1203f6d93aadf6ca4fe81e62a5314a77829dd1f77ba00c7c57246ca4243ca84', 'python3-tomlkit': '10801ca95b33bf95f9c0ec652c9ba7c23168108b26a1cb7068b647021667bc27', 'python3-wsproto': 'cb4daa07a5ba223047eba82cef3cee1e490b9b2a0d929c82b7a4f17e07b4305c', 'seatd': '9c50667cf0621ad5bedd81ef227eece77dee77fa5a6e7576c8e604cd4d892c1d', 'cloud-guest-utils': 'b5fd8e6d440dce886981736b85ea8e80f2d3deb82755125cbd253a038c43e634', 'libxkbcommon-dev': '32710d2dd1d9918b56b08dac7326807c4a752428af601e1523341b4b6d749e62', 'libxinerama-dev': 'b8dd5596bae1181caf8d22571c5b016f6c0ee95f754a468da57aae18bc31a31e', 'php-symfony-config': '8d1162cf8714d62b2c0da195f6fc8dfd511b20bcbe68d1cb24b4e6a9e2f2174f', 'libharfbuzz-dev': '2b8b07fc4c97af21df1ab017c941c1eb5be1e8621f87ffdb4fd31f9295e2573c', 'mate-control-center': '86cbd3526d7ad6ba161c411de3aa0fa95c1b845d32cd6e45379116d5f53f2635'}  # gitleaks:allow (public source SHA-256 hashes)
TEXT = {'ccache': ['Kompilatorcache för snabb omkompilering av C/C++-kod', ['Ccache är en kompilatorcache. Den påskyndar omkompilering genom att lagra tidigare kompileringar och upptäcka när samma kompilering görs igen.']], 'ceph-fuse': ['FUSE-baserad klient för det distribuerade filsystemet Ceph', ['Ceph är ett distribuerat nätverksfilsystem som utformats för att ge god prestanda, tillförlitlighet och skalbarhet. Detta är en FUSE-baserad klient som gör det möjligt att montera ett Ceph-filsystem utan rotbehörighet.', 'Eftersom den FUSE-baserade klienten har vissa inneboende prestandabegränsningar rekommenderas den inbyggda Linux-kärnklienten om möjligt. Om det inte är praktiskt möjligt att läsa in en kärnmodul på grund av otillräckliga rättigheter, en äldre kärna eller liknande fungerar FUSE-klienten.']], 'pim-sieve-editor': ['Redigerare för IMAP Sieve-filter', ['Ett program som hjälper till att redigera IMAP Sieve-filter.']], 'python3-tomlkit': ['TOML-bibliotek för Python som bevarar stilen', ["TOML Kit är ett TOML-bibliotek (Tom's Obvious, Minimal Language) som följer version 1.0.0rc1.", 'Det innehåller en tolk som bevarar alla kommentarer, indrag, blanktecken och elementens interna ordning och gör dem tillgängliga och redigerbara via ett intuitivt API.', 'Du kan också skapa nya TOML-dokument från grunden med de tillhandahållna hjälpfunktionerna.']], 'python3-wsproto': ['Tillståndsmaskinsbaserad implementation av WebSockets-protokollet (Python 3)', ['En implementation av en WebSocket-protokollstack helt i Python. Den är från grunden skriven för att kunna bäddas in i valfritt program och säkerställer att det kan kommunicera via WebSockets enligt RFC 6455 oavsett programmeringsparadigm.', 'Detta är Python 3-paketet.']], 'seatd': ['Minimal tjänst för hantering av platser och användare', ['Lättviktig fristående implementation.']], 'cloud-guest-utils': ['Verktyg för molngäster', ['Detta paket innehåller program som är användbara inuti en molninstans. Det innehåller ”growpart” för att ändra storlek på en partition under uppstart, vilket normalt görs med hjälp av cloud-init.']], 'libxkbcommon-dev': ['Biblioteksgränssnitt till XKB-kompilatorn – utvecklingsfiler', ['xkbcommon är ett bibliotek för att hantera tangentbordsbeskrivningar, däribland att läsa in dem från disk, tolka dem och hantera deras tillstånd. Det är främst avsett för klientverktygslådor, fönstersystem och andra systemprogram, för närvarande bland annat Wayland, kmscon, GTK+ och Clutter.', 'Detta paket innehåller headerfilerna för biblioteket i libxkbcommon0. För den som inte utvecklar programvara har paketet troligen liten nytta.', 'Mer information om X.Org finns på <URL:http://www.X.org>.', 'Modulen finns på https://github.com/xkbcommon/libxkbcommon.git']], 'libxinerama-dev': ['X11-bibliotek för Xinerama-tillägget (headerfiler)', ['libXinerama tillhandahåller ett klientgränssnitt i X Window System till XINERAMA-tillägget till X-protokollet.', 'Xinerama-tillägget, även kallat panoramiX, gör att flera skärmar anslutna till en enda display kan behandlas som en enhet och ger skrivbordsprogram en bättre bild av bildskärmarnas placering.', 'Detta paket innehåller utvecklingsheaderfilerna för biblioteket i libxinerama1. För den som inte utvecklar programvara har paketet troligen liten nytta.', 'Mer information om X.Org finns på <URL:http://www.X.org>.', 'Modulen finns på git://anongit.freedesktop.org/git/xorg/lib/libXinerama']], 'php-symfony-config': ['Läs in konfigurationer från olika datakällor', ['Symfony Config-komponenten tillhandahåller infrastrukturen för att läsa in konfigurationer från olika datakällor och vid behov övervaka dem för ändringar. Ytterligare verktyg för validering, normalisering och hantering av standardvärden ingår.', 'Symfony är ett PHP-ramverk, en uppsättning verktyg och en utvecklingsmetodik.']], 'libharfbuzz-dev': ['Utvecklingsfiler för OpenTypes textformateringsmotor', ['HarfBuzz är en implementation av OpenType Layout-motorn och den skriftspecifika logiken, även kallad formateringsmotorn.', 'Detta paket innehåller headerfilerna och de statiska biblioteken för HarfBuzz-biblioteket.']], 'mate-control-center': ['Verktyg för att konfigurera MATE-skrivbordet', ['MATE:s kontrollcenter innehåller konfigurationspaneler för MATE-skrivbordet. De låter dig ställa in hjälpmedelsfunktioner, skrivbordets teckensnitt, tangentbordets och musens egenskaper, ljud, skrivbordstema och bakgrund, användargränssnittets egenskaper, skärmupplösning och andra MATE-inställningar.', 'Det innehåller också ett gränssnitt till dessa konfigurationspaneler som kan nås från MATE-panelen eller filhanteraren Caja.']]}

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
