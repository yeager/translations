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
EXPECTED_SOURCE = {'fonts-liberation-sans-narrow': '40e68e791b63632769e6e3fdcb8cf9edcb15da60852e186c5804f09ce917751b', 'waydroid': '8e089c8144f684a29bbd7c09e630c8faed7f9cb5f201ec482152bb64c3bd63a7', 'libhash-merge-perl': 'c44c5f33cc668bc104a28562f26fe123bd784a69acc16f41eb8d8eb2876b7261', 'gcc-15-x86-64-linux-gnu': 'cc7d1c1de74598dd00c97668d24776000dffb0799c51d23a1ab16c18e59ffa60', 'libgnome-panel3': '10751f16bc61c12a4e3a102f3d7686549b0240837daec337a59b2c3e33d9690f', 'python3-pythran': '34ab93387d7af3b491d6078b6ac06c6f6f62584ddb3c79733395c751e5305809', 'liblist-allutils-perl': '22a950d33af18b85e05519a8c215db682a43f6ea9e99a06abc11d5f092e2486b', 'firefox-esr-l10n-ja': '5602c46315a2a759a66c2cf2cba8ec7de684a717028b5af02590721475278c67'}  # gitleaks:allow (public source SHA-256 hashes)
TEXT = {'fonts-liberation-sans-narrow': ['Sans serif-typsnitt i smal stil som ersättning för Arial Narrow', ['Typsnitten Liberation Sans Narrow är avsedda att ersätta det vanligt använda Arial Narrow.']], 'waydroid': ['Containerbaserad start av Android på GNU/Linux', ['En containerbaserad metod för att starta ett fullständigt Android-system på vanliga GNU/Linux-system som kör skrivbordsmiljöer baserade på Wayland.', 'Waydroid använder Linux-namnrymder (user, pid, uts, net, mount, ipc) för att köra ett fullständigt Android-system i en container och tillhandahålla Android-program på alla GNU/Linux-baserade plattformar (arm, arm64, x86, x86_64).', 'Android-systemet i containern har direkt åtkomst till nödvändig maskinvara via LXC och binder-gränssnittet.', 'Observera att Waydroid endast fungerar i en Wayland-session.']], 'libhash-merge-perl': ['Perl-modul för att slå ihop hashstrukturer med godtyckligt djup', ['Hash::Merge slår ihop två hashstrukturer med godtyckligt djup till en enda. På varje nivå lägger den till nyckel–värde-par utan konflikter från den ena strukturen till den andra och följer en uppsättning särskilda regler när nyckelvärden står i konflikt, enligt beskrivningen nedan. Hashstrukturen följs rekursivt så att djupt nästlade hashstrukturer på samma nivå slås ihop när deras överordnade strukturer slås ihop. Observera att självreflekterande hashstrukturer eller rekursiva referenser inte hanteras väl av metoden.', 'Värden i hashstrukturer betraktas antingen som ARRAY-referenser, HASH-referenser eller som SCALAR-värden. Som standard klonas data som skickas till sammanslagningsfunktionen med modulen Clone. Vid behov kan detta beteende ändras så att så många av originalvärdena som möjligt används. Se set_clone_behavior.']], 'gcc-15-x86-64-linux-gnu': ['GNU:s C-kompilator för arkitekturen x86_64-linux-gnu', ['Detta är GNU:s C-kompilator för arkitekturen x86_64-linux-gnu, en förhållandevis portabel optimerande kompilator för C.']], 'libgnome-panel3': ['Bibliotek för GNOME Panel-moduler', ['GNOME Flashback fortsätter att tillhandahålla det traditionella skrivbordsgränssnitt som användes i GNOME 2.x, men med modern GNOME-teknik.', 'Detta paket innehåller det delade bibliotek som används av GNOME Panel-moduler.']], 'python3-pythran': ['Förhandskompilator för Python', ['Pythran är en kompilator som i förväg kompilerar en delmängd av språket Python, med fokus på vetenskapliga beräkningar. Den tar en Python-modul som annoterats med några gränssnittsbeskrivningar och omvandlar den till en inbyggd Python-modul med samma gränssnitt, men förhoppningsvis snabbare.', 'Detta paket innehåller Python 3-versionen av biblioteket.']], 'liblist-allutils-perl': ['Perl-omslag för modulerna List::Util och List::MoreUtils', ['Är du trött på att försöka komma ihåg om en viss hjälpfunktion finns i List::Util eller List::MoreUtils? Det är åtminstone författaren. Nu behöver du inte komma ihåg det. List::AllUtils exporterar alla funktioner som någon av de två modulerna definierar.']], 'firefox-esr-l10n-ja': ['Japanskt språkpaket för Firefox ESR', ['Firefox ESR är en kraftfull och utbyggbar webbläsare med stöd för modern webbteknik.', 'Detta paket innehåller lokaliseringen av Firefox ESR till japanska.']]}

def main():
 db = connect()
 selected = []
 for name, (short, paras) in TEXT.items():
  row = db.execute("SELECT source,candidate,item,rank,release FROM jobs WHERE package=? AND source=? AND status IN ('model_pending','needs_check','qa_pending','assistant_compared') ORDER BY CASE WHEN status IN ('model_pending','needs_check','qa_pending') THEN 0 ELSE 1 END,rank LIMIT 1", (name, EXPECTED_SOURCE[name])).fetchone()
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
   updated=db.execute("UPDATE jobs SET status='superseded' WHERE package=? AND source=? AND candidate=? AND status IN ('model_pending','needs_check','qa_pending','assistant_compared')",(name,source,old)).rowcount
   if not updated:continue
   entry=dict(package=name,source_sha256=source,candidate_sha256=new,item=item,status='local_assistant_compared',compared_at=time.time(),independent_account_review=False,manual_note='Assistant compared the complete source and corrected Swedish text, including technical names and paragraph coverage.')
   if new==old:
    db.execute("UPDATE jobs SET status='assistant_compared',item=?,evidence=?,retry=0 WHERE package=? AND source=? AND candidate=?",(json.dumps(item,ensure_ascii=False),json.dumps(entry,ensure_ascii=False),name,source,new))
   else:
    db.execute("INSERT INTO jobs(package,source,candidate,rank,release,item,status,evidence) VALUES(?,?,?,?,?,?,'assistant_compared',?) ON CONFLICT(package,source,candidate) DO UPDATE SET item=excluded.item,evidence=excluded.evidence,status=excluded.status,retry=0 WHERE jobs.status='superseded'",(name,source,new,rank,release,json.dumps(item,ensure_ascii=False),json.dumps(entry,ensure_ascii=False)))
   print(name,'local comparison recorded',flush=True)
 db.close()

if __name__=='__main__':main()
