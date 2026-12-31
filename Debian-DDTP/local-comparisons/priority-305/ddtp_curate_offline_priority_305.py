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
EXPECTED_SOURCE = {'libregexp-pattern-perl': '79a12ac175000c62143d21ff0541c32f28dcf2782c5831c24ca078c72af7730f', 'libstring-license-perl': '61bfd45df54e49cdacbff19bfad7f4272772076e8b32e0c2ac2f31a937eae9de', 'node-isexe': '684d373fd53b4ed3298ca19fa745be99b911fc80a55405f64595d767c03592fc', 'node-wrap-ansi': 'b8b5efee2ec817da351b15a0895586eb440264df7ad59f61fe2864df05754838', 'r-cran-scales': '384e3a68aeffeb1ab1c0cfb4285815364ab2a77a1cf501ea820947c21304cb5a', 'libfftw3-dev': '5aa2c1d78c5de30aef56604da099c272a7fd15ccbb3dfb46ca8ec55c73160aa8', 'libp8-platform2': '51643ac0544f4a7cfff13b452934c4fa03cb0b2296699522b479f5fb7ed7dedd', 'node-write': '61f63fac568240a8743dd6371061478961fa9dde5d337784bac5ef348e9bb8e4', 'ardour-video-timeline': 'e0d747288e3886b711eaefb06232bc8f4d49fcfa3e8e2dc1561de0f2eadbaf9a', 'caja-rename': 'ef5d14def7e9a412a8bcd1ff9ece166a6bd789f2de6a695a799244f6143b3066', 'node-camelcase': '7325f647f3f06f243eaa990f7db33cb498eb7ab2870a0c9a97274d1b29f823c0'}  # gitleaks:allow (public source hashes)
TEXT = {'libregexp-pattern-perl': ['Konvention och ramverk för moduler med samlingar av reguljära uttryck', ['Regexp::Pattern är en konvention för att organisera återanvändbara mönster för reguljära uttryck i moduler och ett ramverk som förenklar användningen av mönstren i program.']], 'libstring-license-perl': ['Identifiera licensangivelser i källkod i en textsträng', ['String::License identifierar licensangivelser i en sträng och serialiserar dem i ett normaliserat format.']], 'node-isexe': ['Minimal modul för att kontrollera om en fil är körbar', ['Denna Node.js-modul låter dig kontrollera om en given fil är körbar, med löften om sådana är tillgängliga och med kontroll av miljövariabeln PATHEXT i Windows.', 'Node.js är en händelsebaserad JavaScript-motor på serversidan.']], 'node-wrap-ansi': ['Radbryt en sträng med ANSI-escape-sekvenser', ['En Node.js-modul som radbryter orden i en sträng vid angiven kolumnbredd och tar hänsyn till den faktiska visuella bredden hos Unicode-tecknen.', 'Node.js är en händelsebaserad JavaScript-motor på serversidan.']], 'r-cran-scales': ['Skalfunktioner för visualisering', ['Grafiska skalor mappar data till estetiska egenskaper och tillhandahåller metoder för att automatiskt bestämma skalstreck och etiketter för axlar och teckenförklaringar.']], 'libfftw3-dev': ['Bibliotek för snabba Fouriertransformer – utvecklingsfiler', ['FFTW-biblioteket beräknar snabba Fouriertransformer (FFT) i en eller flera dimensioner. Det är mycket snabbt. Detta paket innehåller det statiskt länkade biblioteket, huvudfiler och testprogram.', 'Detta paket innehåller huvudfilerna och de statiska biblioteken. Se libfftw3-doc för dokumentation.']], 'libp8-platform2': ['Plattformsstödbibliotek från Pulse-Eight', ['Plattformsstödbibliotek från Pulse-Eight. Det innehåller C++-omslag för plattformsspecifika atomära operationer, trådhantering och socketar samt strängverktyg.']], 'node-write': ['Praktiskt omslag för Node.js filsystemmetoder', ['Skriver data till en fil, ersätter filen om den redan finns och skapar eventuella mellanliggande kataloger om de saknas. Ett tunt omslag kring Nodes inbyggda filsystemmetoder.']], 'ardour-video-timeline': ['Digital ljudarbetsstation – videotidslinje', ['Ardour är en flerkanalig hårddiskinspelare (HDR) och digital ljudarbetsstation (DAW). Det kan användas för att styra, spela in, redigera och köra komplexa ljuduppsättningar.', 'Detta beroendepaket lägger till stöd för videotidslinjer i ardour.']], 'caja-rename': ['Tillägg för namnändring i omgångar för Caja', ['Ett tillägg för filhanteraren Caja som låter användaren byta namn på flera filer eller mappar i ett enda steg.', 'Programmet kan ändra skiftläge, infoga, ersätta och ta bort strängar samt numrera det markerade urvalet. Alla ändringar visas genast i förhandsvisningslistan. Gränssnittet strävar efter att vara så enkelt som möjligt utan förvirrande avancerade åtgärder.']], 'node-camelcase': ['Omvandla en sträng till camelCase', ['Omvandlar en sträng med ord åtskilda av bindestreck, punkter, understreck eller blanksteg till camelCase. Till exempel foo-bar -> fooBar.', 'Node.js är en händelsebaserad JavaScript-motor på serversidan.']]}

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
