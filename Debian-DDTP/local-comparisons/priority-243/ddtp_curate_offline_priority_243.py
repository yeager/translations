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
EXPECTED_SOURCE = {'auctex': 'e5f1052c2be60144a3b1f9ba20c6b5c4eb3ff7f815b50a20a811edc5948fa8d2', 'ingerman': '3225047392583c79913cb988793fd16d854f3978a1950b3c2291c2d7759ccba9', 'ruby-addressable': '48eabd525d28e240f6cf69c00dbfa7981cb6d8227214aebdc1b92514b68323d8', 'elpa-browse-kill-ring': 'caae158969d19c16ade3b5718281666f8b63dc196c1f32f73312ab245134a053', 'elpa-pod-mode': '16f0b54bd96fd520f2ff325e70272d03a376d220c063a1a9548c9b0d1b34112b', 'elpa-diminish': '01de7df3ea5eb1a1e6b33926f475ec6f83321a40a046317c9c67872c10ed1b56', 'elpa-session': '01aae9d1f1bd7e9d278cb5364566ea7932216ebf16ea96eb49c742892484932f', 'ruby-public-suffix': '55b4727c7aef0986d33b7dc6d63a8b59b4cac5fc024d45f1f9703a3dc116e3aa'}
TEXT = {'auctex': ['Integrerad redigeringsmiljö för TeX och liknande', ['AUCTeX är en omfattande, anpassningsbar och integrerad miljö för att skriva indatafiler för TeX/LaTeX/ConTeXt/Texinfo med GNU Emacs.', 'Den stöder bearbetning av källfiler genom att köra TeX och tillhörande verktyg, såsom utdatafilter, efterbearbetningsprogram för att skapa register och bibliografier samt visningsprogram, inifrån Emacs. Med AUCTeX kan du bläddra bland de fel som TeX rapporterar. Markören flyttas då direkt till det rapporterade felet och viss dokumentation om just det felet visas. Detta fungerar även när dokumentet är fördelat över flera filer.', 'AUCTeX kan automatiskt dra in LaTeX-källkod, antingen rad för rad eller för ett helt dokument, och har en särskild dispositionsfunktion som ger god hjälp med att få en överblick över ett dokument.', 'AUCTeX är helt skrivet i Emacs Lisp och kan därför utökas med nya funktioner för särskilda behov. Det innehåller ett stort antal användbara Emacs-makron. Det är ett GNU-projekt och dokumentation om alla dess funktioner finns i Emacs informationsläsare.']], 'ingerman': ['Ny tysk stavningsordbok för ispell', ['Detta är en ordbok för ispell för den nya tyska rättskrivningen (de-DE-1996), som har använts sedan 1998-08-01 och är obligatorisk sedan 2005-08-01.', 'Den bygger på den välkända ordboken hkgerman, som använder den gamla tyska rättskrivningen (de-DE-1901) och finns tillgänglig som paketet iogerman, med många korrigeringar och tillägg.']], 'ruby-addressable': ['Alternativ URI-implementering för Ruby', ['Addressable ersätter den URI-implementering som ingår i Rubys standardbibliotek. Den följer relevanta RFC:er närmare och lägger till stöd för IRI:er och URI-mallar.']], 'elpa-browse-kill-ring': ['Infoga objekt interaktivt från kill-ring', ['Tycker du att ”C-y M-y M-y M-y ...” är ett dåligt sätt att försöka hitta den text du vet att du tog bort för en stund sedan? Då är browse-kill-ring.el något för dig.', 'Observera att kommandot håller reda på det senast visade fönstret för att hantera infogningen av vald text. Det kan få oväntade konsekvenser om du kör ”M-x browse-kill-ring”, sedan byter fönsterkonfiguration och försöker använda samma *Kill Ring*-buffert igen.']], 'elpa-pod-mode': ['Huvudläge i Emacs för redigering av .pod-filer', ['POD-läget är ett enkelt läge för att redigera filer i formatet ”Plain Old Documentation” och POD som är inbäddad i Perl-kod.']], 'elpa-diminish': ['Dölj eller förkorta visningen av mindre lägen i lägesraden', ['Varje mindre läge visar ett ord i lägesraden för att ange att det är aktivt. Det kan göra att andra uppgifter, såsom hur stor del av filen som föregår markören, hamnar utanför skärmens högra kant. För vissa mindre lägen, såsom mouse-avoidance-mode, är visningen slöseri med utrymme eftersom användare vanligtvis ställer in läget i sin .emacs och aldrig ändrar det. För andra lägen, såsom jiggle-mode, är den onödig eftersom det redan finns en visuell indikation på om läget är aktivt.', 'Ett förkortat läge är ett mindre läge vars visning i lägesraden har förkortats, vanligtvis till ingenting. Det går också att förkorta den till ett kortare ord eller en enda bokstav. Detta paket implementerar sådana lägen.']], 'elpa-session': ['Använd variabler, register och buffertpositioner mellan sessioner', ['När du startar Emacs återställer paketet Session olika variabler, till exempel inmatningshistorik, från din senaste session. Det tillhandahåller också en meny med nyligen ändrade eller besökta filer och återställer positionerna i en sådan fil när du besöker den igen.']], 'ruby-public-suffix': ['Domännamnsparser baserad på Public Suffix List', ['PublicSuffix kan parsa och dela upp ett domännamn i toppdomän, domän och underdomäner.', 'Public Suffix List är en katalog över vissa internetdomännamn. Termen är också känd som effektiv toppdomän (eTLD). Listan används för webbapplikationers säkerhets- och integritetspolicyer.']]}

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
