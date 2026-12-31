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
EXPECTED_SOURCE = {'switcheroo-control': '6e498eb4a05625a9dd84a79679a8573faca56c1cd73abce63b15c737203b2ec5', 'libnma-common': 'e0e39c33bf866352bd58bf15563fe3055d3af291c7cc9d5a989f79ca12d2d355', 'ruby-webrick': '731330527b29858cf610b544a38a3fa803e7cc49aa0996de4df96979143601e1', 'libgarcon-gtk3-1-0': '3f31c49c109d6eeca2da1f56a83b29d4ddc826b901943dec5af7f90fe12da1c2', 'python3-debianbts': '8cfea7fa4cbbd70df882b402b2ebcd7b5aacdc24432d34cd2810256cf13bb62e', 'libspelling-common': '844c1849faa9709b8e33e94891f361e3bdb2dfdb25b1d1eb2a8328077611af22', 'zenity-common': 'e0e993d9d7e4d1b6060c8b1c85b6ddaac9b870a8059f84ef61a4bcba43089c26', 'gnome-themes-extra-data': '1f8bbc6a053d769dbcba55035eb04b4d16b0b9d4b4ef1ee768014815cd5fb9ca', 'libtypes-serialiser-perl': '4c68aa5e53fe2a538d64766441d06c36762f812bde93427b7d0d02a49b5f1ae2'}  # gitleaks:allow (public source SHA-256 hashes)
TEXT = {'switcheroo-control': ['D-Bus-tjänst för kontroll av dubbla grafikprocessorer', ['På system med både en integrerad och en dedikerad grafikprocessor tvingar detta paket som standard fram användning av den integrerade grafikprocessorn för att spara ström.', 'Du kan starta enskilda program med den dedikerade grafikprocessorn genom att köra dem med miljövariabeln DRI_PRIME=1. Du kan också högerklicka på programmet (medan det inte körs) i GNOME Shells aktivitetsöversikt och välja alternativet ”Launch using Dedicated Graphics Card”.', 'Om detta standardbeteende inte är lämpligt kan du avinstallera paketet eller ange xdg.force_integrated=0 som ett kommandoradsalternativ för kärnan i starthanteraren.']], 'libnma-common': ['Grafikbibliotek för NetworkManager – översättningar', ['Biblioteket libnma tillhandahåller GTK+-dialogrutor och gränssnittsverktyg för NetworkManager.', 'Detta paket innehåller översättningar och GSettings-schemfiler.']], 'ruby-webrick': ['Verktygslåda för HTTP-servrar i Ruby', ['WEBrick är en verktygslåda för HTTP-servrar som kan konfigureras som HTTPS-server, proxyserver och server för virtuella värdar.', 'Den ingick tidigare i Ruby-tolkens standardbibliotek och finns sedan Ruby 3.0 endast som en fristående gem.']], 'libgarcon-gtk3-1-0': ['Menysbibliotek för Xfce (GTK 3-bibliotek)', ['garcon är en menyimplementation som följer freedesktop.orgs Desktop Menu Specification.', 'Detta paket innehåller stödbiblioteket för GTK 3.']], 'python3-debianbts': ['Python-gränssnitt till Debians felrapporteringssystem', ['Detta paket tillhandahåller modulen debianbts, som gör det möjligt att fråga Debians felrapporteringssystem (BTS) via dess SOAP-gränssnitt och returnerar svaret som inbyggda Python-datatyper.']], 'libspelling-common': ['Bibliotek för stavningskontroll i GTK 4 (gemensamma filer)', ['Ett bibliotek för stavningskontroll i GTK 4, till stor del baserat på stavningskontrollen i GNOME Text Editor och GNOME Builder.', 'Detta paket innehåller arkitekturoberoende filer såsom översättningar.']], 'zenity-common': ['Visa grafiska dialogrutor från skalskript (gemensamma filer)', ['Zenity gör det möjligt att visa GTK+-dialogrutor från skalskript. Det är en omskrivning av kommandot gdialog från GNOME 1.', 'Zenity innehåller ett omslagsskript för gdialog så att det kan användas med äldre skript.', 'Detta paket innehåller arkitekturoberoende filer.']], 'gnome-themes-extra-data': ['Adwaita-tema för GTK 2 och Adwaita-dark för GTK 3 – gemensamma filer', ['Detta paket innehåller gemensamma arkitekturoberoende filer för Adwaita, GNOMEs standardtema, för GTK 2. Motsvarigheten för GTK 3 ingår redan i libgtk-3-0.', 'Paketet gör också den mörka varianten av Adwaita tillgänglig för GTK 3 som ett separat tema, Adwaita-dark. I nyare versioner av GTK 3 har detta ersatts av möjligheten för ett enda tema att erbjuda både ljusa och mörka varianter, som kan väljas i panelen Utseende i GNOMEs inställningsprogram (gnome-control-center).']], 'libtypes-serialiser-perl': ['Modul med enkla datatyper för vanliga serialiseringsformat', ['Types::Serialiser tillhandahåller några extra datatyper som används av vanliga serialiseringsformat såsom JSON och CBOR. Tanken är att ha en samling enkla konstanter och behållare som kan delas av olika implementationer så att de fungerar tillsammans.']]}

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
