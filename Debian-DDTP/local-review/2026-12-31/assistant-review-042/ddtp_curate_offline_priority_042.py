#!/usr/bin/env python3
"""Correct four source-compared drafts, then run all local QA tools."""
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

TEXT = {
 'plasma-workspace-data': ('Datafiler för Plasma Workspace', [
  'Plasma Workspace används som bas för Plasma Desktop, Mobile och Bigscreen. Det innehåller gemensamma KCM-inställningsvyer, miniprogram och flera bibliotek.',
  'Detta paket innehåller datafilerna för Plasma Workspace.']),
 'kinfocenter': ('Visare för systeminformation', [
  'KInfoCenter ger en samlad och lättillgänglig översikt över systemet och skrivbordsmiljön.',
  'Informationscentret består av flera moduler. Varje modul är ett separat program, men informationscentret samlar alla dessa program på ett lättillgängligt ställe.']),
 'libspelling-common': ('Bibliotek för stavningskontroll i GTK 4 (gemensamma filer)', [
  'Ett bibliotek för stavningskontroll i GTK 4 som till stor del bygger på stavningskontrollen i GNOME Text Editor och GNOME Builder.',
  'Detta paket innehåller arkitekturoberoende filer, till exempel översättningar.']),
 'zenity-common': ('Visa grafiska dialogrutor från skalskript (gemensamma filer)', [
  'Med Zenity kan du visa GTK+-dialogrutor från skalskript. Det är en omskrivning av kommandot gdialog från GNOME 1.',
  'Zenity innehåller ett omslagsskript för gdialog och kan därför användas med äldre skript.',
  'Detta paket innehåller arkitekturoberoende filer.']),
 'python3-setproctitle': ('Setproctitle-implementation för Python 3', [
  'Biblioteket låter en process ändra sin titel, så som den visas av systemverktyg som ps och top.',
  'Att ändra titeln är främst användbart i system med flera processer, till exempel när en huvudprocess förgrenas. Genom att ändra barnprocessernas titlar kan man se vilken uppgift varje process arbetar med. Tekniken används exempelvis av PostgreSQL och OpenSSH Server.',
  'Detta är Python 3-paketet.']),
 'plasma-desktop-data': ('Verktyg och gränssnittskomponenter för skrivbordet – datafiler', [
  'Plasma Desktop erbjuder ett vackert skrivbord som drar full nytta av modern datorteknik. Med visuella effekter och skalbar grafik blir skrivbordsupplevelsen både mjuk och behaglig för ögat. Plasma Desktops utseende ger inte bara skönhet, utan används också för att effektivt stödja och förbättra ditt arbete vid datorn utan att distrahera.',
  'Detta paket ingår i KDE Plasma.',
  'Detta paket innehåller datafilerna för Plasmaskalet.']),
 'gnome-themes-extra-data': ('Adwaita GTK 2-tema och Adwaita-dark GTK 3-tema – gemensamma filer', [
  'Detta paket innehåller de gemensamma arkitekturoberoende filerna för Adwaita, GNOME:s standardtema, för GTK 2-verktygslådan. Motsvarigheten för GTK 3 ingår redan i libgtk-3-0.',
  'Paketet gör också den mörka varianten av Adwaita tillgänglig för GTK 3 som ett separat Adwaita-dark-tema. I nyare versioner av GTK 3 har detta ersatts av möjligheten för ett enda tema att erbjuda både ljusa och mörka varianter, som kan väljas i panelen Utseende i GNOME:s inställningsprogram (gnome-control-center).']),
}

def main():
 db = connect()
 selected = []
 for name, (short, paras) in TEXT.items():
  row = db.execute("SELECT source,candidate,item,rank,release FROM jobs WHERE package=? AND status IN ('model_pending','needs_check') ORDER BY rank LIMIT 1", (name,)).fetchone()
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
   updated=db.execute("UPDATE jobs SET status='superseded' WHERE package=? AND source=? AND candidate=? AND status IN ('model_pending','needs_check')",(name,source,old)).rowcount
   if not updated:continue
   entry=dict(package=name,source_sha256=source,candidate_sha256=new,item=item,status='local_assistant_compared',compared_at=time.time(),independent_account_review=False,manual_note='Assistant compared the complete source and corrected Swedish text, including technical names and paragraph coverage.')
   if new==old:
    db.execute("UPDATE jobs SET status='assistant_compared',item=?,evidence=?,retry=0 WHERE package=? AND source=? AND candidate=?",(json.dumps(item,ensure_ascii=False),json.dumps(entry,ensure_ascii=False),name,source,new))
   else:
    db.execute("INSERT OR IGNORE INTO jobs(package,source,candidate,rank,release,item,status,evidence) VALUES(?,?,?,?,?,?,'assistant_compared',?)",(name,source,new,rank,release,json.dumps(item,ensure_ascii=False),json.dumps(entry,ensure_ascii=False)))
   print(name,'local comparison recorded',flush=True)
 db.close()

if __name__=='__main__':main()
