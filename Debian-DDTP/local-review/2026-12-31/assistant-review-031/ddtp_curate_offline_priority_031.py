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
 'libsbc1': ('SBC-bibliotek – körningsversion', [
  'Detta tillhandahåller biblioteket och verktyget som hanterar SBC (subbandkodek) i A2DP (Advanced Audio Distribution Profile).',
  'Detta paket innehåller SBC:s körningsbibliotek.']),
 'switcheroo-control': ('D-Bus-tjänst för att kontrollera tillgången till dubbla GPU:er', [
  'På system med både en integrerad och en dedikerad GPU tvingar detta paket som standard fram användning av den integrerade GPU:n för att spara ström.',
  'Du kan starta enskilda program med den dedikerade GPU:n genom att köra dem med miljövariabeln DRI_PRIME=1. Du kan också högerklicka på programmet (när det inte körs) i GNOME Shells aktivitetsöversikt och välja alternativet "Starta med dedikerat grafikkort".',
  'Om detta standardbeteende inte är lämpligt kan du avinstallera paketet eller ange xdg.force_integrated=0 som ett kommandoradsalternativ för kärnan i startladdaren.']),
 'libnma-common': ('Grafiskt NetworkManager-bibliotek – översättningar', [
  'Biblioteket libnma tillhandahåller GTK+-dialogrutor och verktyg för användargränssnittet till NetworkManager.',
  'Detta paket innehåller översättningar och GSettings-schemafiler.']),
 'libnma-gtk4-0': ('Grafiskt GTK 4-bibliotek för NetworkManager', [
  'Detta bibliotek tillhandahåller GTK 4-dialogrutor och verktyg för användargränssnittet till NetworkManager.']),
 'libportal1': ('Flatpak-portalbibliotek – del utan grafiskt gränssnitt', [
  'libportal tillhandahåller C-API:er i GIO-stil för de flesta Flatpak-portalers D-Bus-gränssnitt. Det är främst avsett för installation i Flatpak-körmiljöer, där program kan använda det för att kommunicera med portaler. Det kan också användas för att testa portaltjänsterna.',
  'Se beskrivningen av paketet xdg-desktop-portal för mer information om portaler.',
  'Detta paket innehåller det delade biblioteket för användning av portaler utan grafiskt gränssnitt.']),
 'libnma0': ('Grafiskt bibliotek för NetworkManager', [
  'Detta bibliotek tillhandahåller GTK 3-dialogrutor och verktyg för användargränssnittet till NetworkManager.']),
 'libcanberra-gtk3-module': ('Översätter signaler från GTK 3-widgetar till händelseljud', [
  'En GtkModule som automatiskt ansluter till alla slags händelser i ett GTK+ 3.0-program och genererar ljudhändelser från dem.']),
 'libwww-perl': ('Enkelt och konsekvent gränssnitt till World Wide Web', [
  'libwww-perl (även känt som LWP) är en samling Perl-moduler som tillhandahåller ett enkelt och konsekvent programmeringsgränssnitt (API) till World Wide Web. Bibliotekets främsta syfte är att tillhandahålla klasser och funktioner som gör det möjligt att skriva webbklienter. Det innehåller också moduler för allmänna ändamål samt en enkel HTTP/1.1-kompatibel serverimplementation.']),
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
