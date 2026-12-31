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
EXPECTED_SOURCE = {'libmartchus-qtutilities6': 'de9f9bbd4080cae9d06bd81ef2ba22e738327cee94e9c823caeb11139bc15644', 'libstaroffice-0.0-0': 'b92ebb31b65b8f3941965aaad01aaa0b448d20bb0cddd60bbae3e637b129373c', 'exfat-fuse': 'a2de10b841037b6cd4527ded1048879e9a44d5693b3ff91d6e63f3332844a911', 'libpython3.15-stdlib': '9d457883ed06603542fb3312dd4b16c85dcb46cd228ca6d1c175f8907541781e', 'python3-multivolumefile': '874ec05bdad364d9dd0a55ee1e7df67f78eed6fb96d38ad3a14006cc5c428a9b', 'tlp-pd': '905d2ba19cd491acf08eef34bdf77638e0fcc1838ffb5e00e7f3b9cdede14eed', 'libepubgen-0.1-1': '236df37861cae55aca65df12a906a7bfe247719ade7fb95546234d9b812863eb', 'libkcddb6-5': '654aa556a684d724908ea4cf27febf61c480525eefd162674a1222fda8852335', 'libsexp2': '92132974275ff9a79d355b51f3df1b2d801c959bf7ed6d479c575a80d0c6b5a0', 'libmwaw-0.3-3': '4fdeef9a6ee6e0439155140ff5dc2caa6ed60ae4927a51401f1a002ee84954d7'}  # gitleaks:allow (public source hashes)
TEXT = {'libmartchus-qtutilities6': ['Gemensamma Qt-funktioner för Martchus program', ['Martchus-qtutilities innehåller Qt-relaterade C++-klasser och rutiner för bland annat dialogrutor, komponenter och modeller som används i Martchus program.']], 'libstaroffice-0.0-0': ['Importfilterbibliotek för StarOffice-dokument', ['Syftet med libstaroffice är att skapa ett filter för äldre StarOffice-dokument (.sdc, .sdw med flera) baserat på librevenge (se https://sourceforge.net/p/libwpd/wiki/librevenge/ och http://www.documentliberation.org/projects/).']], 'exfat-fuse': ['Drivrutin för läsning och skrivning av exFAT för FUSE', ['fuse-exfat är en drivrutin för läsning och skrivning som implementerar Extended File Allocation Table som ett filsystem i användarrymden. Ett monteringshjälpprogram finns under namnet mount.exfat-fuse.']], 'libpython3.15-stdlib': ['Interaktivt objektorienterat högnivåspråk (standardbibliotek, version 3.15)', ['Python är ett interaktivt objektorienterat högnivåspråk. Version 3.15 innehåller ett omfattande klassbibliotek med många praktiska funktioner för nätverksprogrammering, systemadministration, ljud och grafik.', 'Detta paket innehåller standardbiblioteket för Python 3.15. Det används normalt inte fristående utan som beroende för python3.15.']], 'python3-multivolumefile': ['Omslag för filer med flera volymer', ['MultiVolumefile är ett Python-bibliotek som tillhandahåller ett filobjekt som omsluter flera filer så att de fungerar som en enda fil. Det ärver klassen io.RawIOBase och stöder vissa av dess standardmetoder.']], 'tlp-pd': ['Växla energiprofiler från skrivbordet', ['TLP Profiles Daemon (tlp-pd) är ett tillägg till TLP. Det implementerar D-Bus-gränssnittet som låter skrivbordsmiljöer visa en växlare för energiprofiler. Tillsammans med TLP, som tillämpar de anpassningsbara profilerna i bakgrunden, ersätter det power-profiles-daemon.']], 'libepubgen-0.1-1': ['Bibliotek för att skapa EPUB-dokument', ['Detta är ett bibliotek för att skapa EPUB-dokument. Det kan kopplas direkt till importfilter baserade på librevenge.']], 'libkcddb6-5': ['CDDB-bibliotek för KDE-plattformen (körningsbibliotek)', ['Biblioteket KDE Compact Disc DataBase tillhandahåller ett API för program som använder KDE-plattformen för att hämta och skicka information om ljud-cd-skivor via internet.', 'Detta paket ingår i KDE:s multimediemodul.']], 'libsexp2': ['Litet och snabbt bibliotek för S-uttryck', ['Biblioteket är avsett för utvecklare som vill hantera (läsa, tolka, ändra och skapa) symboliska uttryck (S-uttryck) från C- eller C++-program.', 'Detta paket innehåller det delade bibliotek som behövs vid körning.']], 'libmwaw-0.3-3': ['Importbibliotek för vissa äldre Mac-textdokument', ['libmwaw innehåller importfilter för äldre Mac-textdokument (MacWrite, ClarisWorks med flera) baserade på libwpd.']]}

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
