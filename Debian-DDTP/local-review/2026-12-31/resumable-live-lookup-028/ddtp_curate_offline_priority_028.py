#!/usr/bin/env python3
"""Source-compared Swedish drafts; retain exact revision evidence offline."""
import hashlib
import json
import sqlite3
import subprocess
import sys
import textwrap
import time
from pathlib import Path
from ddtp_offline_review import ROOT, SPOOL, connect
from ddtp_queue_correct_worker import sha, candidate_sha
from ddtp_send_parallel import validate
from ddtp_structure_gate import structure_issues
from ddtp_surface_language import issues

TEXT = {
 'libjson-c5': ('Bibliotek för JSON-hantering – delat bibliotek', [
  'Med detta bibliotek kan du enkelt skapa JSON-objekt i C, skriva ut dem som JSON-formaterade strängar och tolka JSON-formaterade strängar tillbaka till JSON-objektens C-representation.']),
 'libffi8': ('Körningsbibliotek för gränssnitt till externa funktioner', [
  'Ett gränssnitt till externa funktioner gör det möjligt för kod skriven i ett språk att anropa kod skriven i ett annat språk. Det kallas vanligen ett FFI (Foreign Function Interface).']),
 'libgdbm6t64': ('GNU dbm-databasrutiner (körningsversion)', [
  'GNU dbm (”gdbm”) är ett bibliotek med databasfunktioner som använder utökningsbar hashning och fungerar ungefär som de vanliga ”dbm”-funktionerna i UNIX.',
  '”gdbm” används främst för att lagra nyckel/värde-par i en datafil och tillhandahåller därmed en beständig version av den abstrakta datatypen ”dictionary” (”hash” för Perl-programmerare).']),
 'libtirpc3t64': ('Transportoberoende RPC-bibliotek', [
  'Detta paket innehåller en portning av Suns transportoberoende RPC-bibliotek till Linux. Biblioteket är avsett att ersätta RPC-koden i GNU:s C-bibliotek och ger bland annat stöd för RPC och därmed NFS över IPv6.']),
 'liblerc4': ('Bibliotek för rasterkomprimering med begränsat fel', [
  'LERC är ett bild- eller rasterformat med öppen källkod som stöder snabb kodning och avkodning för alla pixeltyper, inte bara RGB eller Byte. Vid kodningen anger användaren det största komprimeringsfelet per pixel. På så sätt bevaras originalbildens precision inom de felgränser som användaren anger.']),
 'libexif12': ('Bibliotek för att tolka EXIF-filer', [
  'De flesta digitalkameror skapar EXIF-filer, som är JPEG-filer med extra taggar som innehåller information om bilden. EXIF-biblioteket gör det möjligt att tolka en EXIF-fil och läsa data från dessa taggar.']),
 'libcanberra0': ('Enkelt abstrakt gränssnitt för uppspelning av händelseljud', [
  'libcanberra definierar ett enkelt abstrakt gränssnitt för uppspelning av händelseljud.',
  'För att identifiera händelseljud förlitar sig libcanberra på XDG:s specifikation för ljudnamngivning. På Unix/Linux hittas rätt ljud att spela upp via de mekanismer som definieras i XDG:s specifikation för ljudteman.']),
 'libcdio19t64': ('Bibliotek för läsning och styrning av CD-ROM', [
  'Detta bibliotek kapslar in läsning och styrning av CD-ROM. Program som vill slippa ta hänsyn till operativsystemets och enhetens specifika egenskaper för en CD-ROM kan använda biblioteket.',
  'Det finns visst stöd för diskavbildningsformat som BIN/CUE och NRG. Program som använder biblioteket kan därför också läsa diskavbildningar som om de vore CD-skivor.']),
 'libonig5': ('Bibliotek för reguljära uttryck', [
  'Oniguruma är ett bibliotek för att arbeta med reguljära uttryck.',
  'Det går att ange en separat teckenkodning för varje objekt med ett reguljärt uttryck.']),
 'libxklavier16': ('Högnivå-API för X Keyboard Extension', [
  'Libxklavier ger programmerare ett API för åtkomst till X Keyboard Extension på en högre nivå för att underlätta utveckling av XKB-relaterade program.']),
}


def main():
 db = connect()
 accepted = []
 for name, (short, paras) in TEXT.items():
  found = db.execute("SELECT source,candidate,item,rank,release FROM jobs WHERE package=? "
                     "AND status='model_pending' ORDER BY rank LIMIT 1", (name,)).fetchone()
  if not found:
   continue
  source, old, raw, rank, release = found
  item = json.loads(raw)
  if sha(item['original_short'], item['original_long']) != source or candidate_sha(item) != old:
   raise ValueError('Source or candidate mismatch: ' + name)
  long = '\n .\n'.join(textwrap.fill(p, 79, initial_indent=' ', subsequent_indent=' ',
                                    break_long_words=False, break_on_hyphens=False) for p in paras)
  revised = dict(item, candidate_short=short, candidate_long=long, language_checked=True,
                 second_pass_checked=False, advisory_only=True)
  validate(revised)
  if structure_issues(item['original_long'], long) or issues(revised):
   raise ValueError('Language gate: ' + name + ' ' + str(issues(revised)))
  accepted.append((name, source, old, revised, rank, release))
 if not accepted:
  return
 rows = [r[3] for r in accepted]
 token = hashlib.sha256(json.dumps(rows, sort_keys=True, ensure_ascii=False).encode()).hexdigest()[:20]
 batch = SPOOL / ('batch-' + token + '.json')
 if not batch.exists():
  batch.write_text(json.dumps(rows, ensure_ascii=False, indent=2) + '\n')
 subprocess.run([sys.executable, str(ROOT / 'ddtp_alla_granskningar.py'), str(batch)],
                check=True, cwd=ROOT, timeout=900)
 report = json.loads(batch.with_name(batch.stem + '-alla-granskningar.json').read_text())
 assert report['batch_sha256'] == hashlib.sha256(batch.read_bytes()).hexdigest()
 checks = {r['package']: r for r in report['rows']}
 with db:
  for name, source, old, item, rank, release in accepted:
   q = checks[name]
   new = candidate_sha(item)
   if not q['all_five_reports_current'] or q['lint_errors'] or q['candidate_sha256'] != new:
    continue
   updated = db.execute("UPDATE jobs SET status='superseded' WHERE package=? AND source=? "
                        "AND candidate=? AND status='model_pending'", (name,source,old)).rowcount
   if not updated:
    continue
   evidence = dict(package=name, source_sha256=source, candidate_sha256=new, item=item,
       status='local_assistant_compared', compared_at=time.time(),
       manual_note='Assistant compared the complete English source and Swedish draft, including technical terms and paragraph coverage.')
   if new == old:
    db.execute("UPDATE jobs SET status='assistant_compared',item=?,evidence=?,retry=0 "
               "WHERE package=? AND source=? AND candidate=?",
               (json.dumps(item,ensure_ascii=False),json.dumps(evidence,ensure_ascii=False),name,source,new))
   else:
    db.execute("INSERT OR IGNORE INTO jobs(package,source,candidate,rank,release,item,status,evidence) "
               "VALUES(?,?,?,?,?,?,'assistant_compared',?)",
               (name,source,new,rank,release,json.dumps(item,ensure_ascii=False),
                json.dumps(evidence,ensure_ascii=False)))
   print(name, 'local comparison recorded', flush=True)
 db.close()


if __name__ == '__main__':
 main()
