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
EXPECTED_SOURCE = {'ipp-usb': '5532d84ee43510f2309a440941eb61a0b50e74b9657210d7b8a93fad5ecb3298', 'libsbc1': 'd480e610644f8cba653128b590cac626293aac5357a6df0aaf41b5cf213f46a1', 'switcheroo-control': '6e498eb4a05625a9dd84a79679a8573faca56c1cd73abce63b15c737203b2ec5', 'libnma-common': 'e0e39c33bf866352bd58bf15563fe3055d3af291c7cc9d5a989f79ca12d2d355'}
TEXT = {'ipp-usb': ['Demon för stöd för IPP över USB för skrivare', ['ipp-usb är en drivrutin i användarutrymmet för USB-enheter (skrivare, skannrar och multifunktionsenheter) som stöder protokollet IPP över USB. Den gör att dessa USB-enheter kan visas som vanliga nätverksskrivare.', 'Den är avsedd att ersätta demonen ippusbxd, som tidigare användes för detta ändamål. Jämfört med ippusbxd har arkitekturen omarbetats grundligt och alla dess större brister och problem har åtgärdats.']], 'libsbc1': ['SBC-bibliotek – körningsbibliotek', ['Detta tillhandahåller biblioteket och verktyget som hanterar SBC (subband codec) i A2DP (Advanced Audio Distribution Profile).', 'Detta paket innehåller körningsbiblioteket för sbc.']], 'switcheroo-control': ['D-Bus-tjänst för att kontrollera tillgången till dubbla GPU:er', ['På system med både en integrerad och en dedikerad GPU gör detta paket som standard att den integrerade GPU:n används för att spara ström.', 'Du kan starta enskilda program med den dedikerade GPU:n genom att köra dem med miljövariabeln DRI_PRIME=1. Du kan också högerklicka på programmet (när det inte körs) i GNOME Shells aktivitetsöversikt och välja alternativet ”Starta med dedikerat grafikkort”.', 'Om detta standardbeteende inte passar kan du avinstallera paketet eller ange xdg.force_integrated=0 som ett kommandoradsalternativ för kärnan i startladdaren.']], 'libnma-common': ['NetworkManager GUI-bibliotek – översättningar', ['Biblioteket libnma tillhandahåller GTK+-dialogrutor och verktyg för användargränssnittet i NetworkManager.', 'Detta paket innehåller översättningar och GSettings-schemafiler.']]}

def main():
 db = connect()
 selected = []
 for name, (short, paras) in TEXT.items():
  row = db.execute("SELECT source,candidate,item,rank,release FROM jobs WHERE package=? AND source=? AND status IN ('manual_required','model_pending','needs_check','assistant_compared') ORDER BY CASE WHEN status IN ('manual_required','model_pending','needs_check') THEN 0 ELSE 1 END,rank LIMIT 1", (name, EXPECTED_SOURCE[name])).fetchone()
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
   updated=db.execute("UPDATE jobs SET status='superseded' WHERE package=? AND source=? AND candidate=? AND status IN ('manual_required','model_pending','needs_check','assistant_compared')",(name,source,old)).rowcount
   if not updated:continue
   entry=dict(package=name,source_sha256=source,candidate_sha256=new,item=item,status='local_assistant_compared',compared_at=time.time(),independent_account_review=False,manual_note='Assistant compared the complete source and corrected Swedish text, including technical names and paragraph coverage.')
   if new==old:
    db.execute("UPDATE jobs SET status='assistant_compared',item=?,evidence=?,retry=0 WHERE package=? AND source=? AND candidate=?",(json.dumps(item,ensure_ascii=False),json.dumps(entry,ensure_ascii=False),name,source,new))
   else:
    db.execute("INSERT INTO jobs(package,source,candidate,rank,release,item,status,evidence) VALUES(?,?,?,?,?,?,'assistant_compared',?) ON CONFLICT(package,source,candidate) DO UPDATE SET item=excluded.item,evidence=excluded.evidence,status=excluded.status,retry=0 WHERE jobs.status='superseded'",(name,source,new,rank,release,json.dumps(item,ensure_ascii=False),json.dumps(entry,ensure_ascii=False)))
   print(name,'local comparison recorded',flush=True)
 db.close()

if __name__=='__main__':main()
