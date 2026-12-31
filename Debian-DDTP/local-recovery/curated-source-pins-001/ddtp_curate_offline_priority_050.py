#!/usr/bin/env python3
"""Correct twelve source-compared drafts, then run all local QA tools."""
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

# Exact source revisions used for this curated batch.
EXPECTED_SOURCE = {'installation-report': 'e70bcf4e68037357f4a277f36bd89e6557bc8b55205feaac69b7dadb426a4219', 'libhtml-parser-perl': '71f511724aef6dcb53707722c0fad56f2c1e1d4aefedf1c99bcb06d91d21ac7e', 'libgirepository-2.0-0': 'f8b6b69f28adddde019abf07dfe34f84719a52182a314035fbb8f3ca83ac1d87', 'libdjvulibre21': 'fb6a345ea4b857dfcae416952c7f92cd4a9d9cc4ef484ec1b6a543434b6bc094', 'gimp-data': 'f20dddf8015e11f8c3e55e84b2fcf7dbda632c3fad3b84f7d350615442fa2ffe', 'libkf5guiaddons-data': '9c0c00cb5d6e96e365be38882b105e37aca5494e5451ea4dd4ad535300f14895', 'tini': 'a5dde25bd0b3eb1996abb1f2d252377ebdb2bfdaf3bc25a92031af5798ad5e59', 'libreoffice-style-elementary': '2d3ea22abb30587523937ebccf549f4f6c0f4814f41ebf8d4ec1a8ff3d996798', 'liblzf1': 'bae1dee0285d383b0ab4f63bfa322ddb6756b4831887ba5c3a31e5e6402f539c', 'libopenh264-8': '371783d49946a05190edf4b64e7de316a2494b3f1a75e7fe75d5b1f81de17a92', 'totem-common': '9649e4a41b4287ecc623fbc22e6664870bbd26e2958fb9be422f618c4f585b2b', 'libkgapi-data': '81e608919bb4fc553102cbfcacd54ecdd19a916fe5e8f880ef1b5f075a4c8ca8'}  # gitleaks:allow - public source SHA256 digests

TEXT = {
 'installation-report': ('Systeminstallationsrapport', [
  'Detta paket innehåller instruktioner och program för att rapportera installationen av ett nytt system. Det kan hjälpa dig att fylla i en installationsrapport och skicka den till Debians felrapporteringssystem.',
  'Om paketet rensas tas loggarna från systemets installation bort.']),
 'libhtml-parser-perl': ('Samling moduler för att tolka HTML-textdokument', [
  'HTML::Parser är en samling moduler som är användbara för att hantera HTML-dokument. Dessa moduler ingick tidigare i libwww-perl-distributionen men har nu skilts ut för att underlätta separat utveckling.',
  'Objekt av klassen HTML::Parser känner igen markeringar och skiljer dem från innehållsdata. När olika slags markeringar känns igen anropas motsvarande händelsehanterare. Dokumentet som ska tolkas kan också tillhandahållas i godtyckliga delar, vilket gör det möjligt att tolka nätverksdokument allt eftersom de tas emot.']),
 'libgirepository-2.0-0': ('GLib-bibliotek för körning med GObject-introspektionsdata', [
  'GLib är ett bibliotek som innehåller många användbara C-rutiner för bland annat träd, hashtabeller, listor och strängar. Det är ett användbart C-bibliotek för allmänna ändamål som används av projekt som GTK+, GIMP och GNOME.',
  'Detta paket innehåller det delade bibliotek som språkbindningar som PyGObject och gjs använder för att anropa GObject-metoder.']),
 'libdjvulibre21': ('Körtidsstöd för bildformatet DjVu', [
  'DjVu-bibliotek för körning.']),
 'gimp-data': ('Datafiler för GIMP', [
  'Detta paket innehåller arkitekturoberoende stödfiler för användning med GIMP.']),
 'libkf5guiaddons-data': ('Ytterligare tillägg för QtGui', [
  'Qt-komponenter för färger, typsnitt och text',
  'Detta paket innehåller gemensamma datafiler.']),
 'tini': ('Minimal, fullgod init-process för containrar', [
  'Tini är en mycket enkel init-process.',
  'Tini startar en enda underprocess och väntar på att den ska avslutas. Under tiden städar den bort zombieprocesser och vidarebefordrar signaler. Tini är avsett att köras i en container.']),
 'libreoffice-style-elementary': ('Kontorssvit – symbolstilen Elementary', [
  'LibreOffice är en fullfjädrad kontorssvit som i stort sett kan ersätta Microsoft(R) Office direkt.',
  'Detta paket innehåller symbolstilen \"elementary\", som är standardstil för GTK+/Gnome.']),
 'liblzf1': ('Mycket litet bibliotek för datakomprimering', [
  'Detta bibliotek implementerar den mycket snabba LZF-komprimeringsalgoritmen, skriven i C. Kompressionsgraden är måttlig, 40 till 50 procent för typiska binärdata, men dekomprimeringen går i princip lika snabbt som en ooptimerad memcpy.']),
 'libopenh264-8': ('OpenH264-videokodek', [
  'OpenH264 är ett kodekbibliotek som stöder H.264-kodning och avkodning. Det lämpar sig för användning i realtidsprogram som WebRTC.']),
 'totem-common': ('Datafiler för mediaspelaren Totem', [
  'Totem är en enkel men funktionsrik mediaspelare för GNOME som kan läsa ett stort antal filformat.',
  'Detta paket innehåller gemensamma datafiler och översättningar.']),
 'libkgapi-data': ('Google API-bibliotek för KDE – datafiler', [
  'LibKGAPI, som tidigare kallades LibKGoogle, är ett C++-bibliotek som implementerar API:er för olika Google-tjänster.',
  'Detta paket innehåller datafiler.']),
}

def main():
 db = connect()
 selected = []
 for name, (short, paras) in TEXT.items():
  row = db.execute("SELECT source,candidate,item,rank,release FROM jobs WHERE package=? AND source=? AND status IN ('model_pending','needs_check','assistant_compared') ORDER BY rank LIMIT 1", (name, EXPECTED_SOURCE[name])).fetchone()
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
