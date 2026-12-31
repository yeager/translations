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
EXPECTED_SOURCE = {'duplicity': 'adf77e2364767b5c639bfb7a20dc3b3f7c9d2517d5796ec1b6c57c4fb6f8e394', 'libimport-into-perl': '7b79da4f760dacc9058309a6ee545c10b1ce9ed4a0b8524fefe254dfcd07ea89', 'liblist-moreutils-xs-perl': '0be7315f8c501f20c6fa6c610d8f292df9367e565d2259bcf78b697287327955', 'gnome-tour': 'b2ac7f7d797d73ff52ae6abc45f4eea6c73ad6bea723366e35e41ae9d3396cbc', 'earlyoom': '52aaf6591a8caa7320661ef38fbc3e29d81ca9424e4022d4b0bbe78713a3f014', 'gnome-shell-extensions-common': '93c08c9a334c35803f475bf32ba05c0499cc1e5f18fa5b89f75c46afd96a517b', 'waybar': '74ebd410de2d45d8652a876749f5ec2747d895d7833ab44a38d44ff628c2f25e', 'tk8.6-blt2.5': '6d0dd170f5b7639df4499984123a4deca6bb6b044973cdbdd77e2657a0f36f47'}
TEXT = {'duplicity': ['Krypterad säkerhetskopiering med låg bandbreddsförbrukning', ['Duplicity säkerhetskopierar kataloger genom att skapa krypterade volymer i tar-format och ladda upp dem till en fjärransluten eller lokal filserver. Eftersom duplicity använder librsync är de inkrementella arkiven utrymmeseffektiva och registrerar endast de delar av filerna som har ändrats sedan den senaste säkerhetskopieringen. Eftersom duplicity använder GnuPG för att kryptera och/eller signera dessa arkiv är de skyddade mot spioneri och/eller ändringar som servern gör.']], 'libimport-into-perl': ['Modul för att importera paket till andra paket', ['Import::Into skapar en global metod, import::into, som du kan anropa på vilket paket som helst för att importera det till ett annat paket. Detta är användbart eftersom det finns många olika sätt att skriva exportörer. Vissa använder Exporter, andra Sub::Exporter, Moose::Exporter eller Exporter::Declare och vissa saker är pragmor.', 'Om du vill återexportera andra saker måste du veta vilken som är vilken. Exporter-underklasser tillhandahåller export_to_level, men om de har åsidosatt sin importmetod finns inga garantier. Sub::Exporter tillhandahåller en into-parameter, men det är inte trivialt att avgöra vad som använde den. Pragmor behöver få sin importmetod anropad direkt eftersom de påverkar den aktuella kompileringsenheten. Import::Into kan användas för att importera paket till andra paket utan att man behöver hantera de särskilda detaljerna i varje exportmetod.']], 'liblist-moreutils-xs-perl': ['Perl-modul med kompilerade List::MoreUtils-funktioner', ['List::MoreUtils::XS är en bakände för List::MoreUtils. Även om den i praktiken kan användas oberoende av List::MoreUtils är den tekniskt sett beroende av List::MoreUtils. Eftersom den bara är en bakände är API:et inte offentligt och kan ändras utan förvarning.', 'List::MoreUtils tillhandahåller några enkla men ofta behövda listfunktioner som inte kommer att ingå i List::Util.']], 'gnome-tour': ['Guidad tur och välkomstprogram för GNOME', ['Det här enkla programmet har varit en del av välkomstupplevelsen vid första körningen av GNOME sedan version 3.38.']], 'earlyoom': ['OOM-demon för tidig åtgärd', ['Earlyoom är en OOM-processhanterare i användarutrymmet som kan förhindra att systemet slutar svara på grund av växling till swap, vilket är mest sannolikt när det finns mycket swap och minnet är knappt. Den kontrollerar regelbundet mängden tillgängligt minne och swap. När båda ligger under ett förkonfigurerat värde avslutar den den största processen.']], 'gnome-shell-extensions-common': ['Gemensamma filer för officiella GNOME Shell-tillägg', ['GNOME Shell kan utökas med hjälp av tillägg. Det här paketet innehåller gemensamma datafiler såsom översättningar för de officiella GNOME Shell-tilläggen.']], 'waybar': ['Mycket anpassningsbar Wayland-panel för Sway- och wlroots-baserade kompositörer', ['Waybar är en mycket anpassningsbar Wayland-panel för Sway- och wlroots-baserade kompositörer. Den har appletar som visar information om Sway (arbetsytor, bindningsläge, namnet på det fokuserade fönstret), lokal tid, batteri, nätverk, PulseAudio, minne, genomsnittlig CPU-belastning och anpassade skript.']], 'tk8.6-blt2.5': ['Grafiktilläggsbibliotek för Tcl/Tk – bibliotek', ['BLT är ett bibliotek med användbara tillägg för språket Tcl och den populära grafiska verktygslådan Tk. Det lägger till datatyper för vektorer och träd, bakgrundskörning och några felsökningsverktyg i Tcl samt tillhandahåller flera nya komponenter för Tk, däribland grafer, stapeldiagram, träd, flikar, splines och hyperlänkar, samt en ny geometrimanager, stöd för dra och släpp och mycket mer.', 'Detta paket innehåller allt du behöver för att använda BLT med dina Tcl/Tk-skript och Tcl/Tk-aktiverade program.']]}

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
