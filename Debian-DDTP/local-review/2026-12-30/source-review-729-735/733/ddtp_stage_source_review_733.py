#!/usr/bin/env python3
"""Replace flagged batch 527 drafts after comparison with the English source."""
import fcntl, hashlib, json, os, shutil, subprocess, sys, tempfile, textwrap
from pathlib import Path
from ddtp_autonomous_intake import write_json
from ddtp_queue_correct_worker import candidate_sha
from ddtp_send_parallel import validate
from ddtp_structure_gate import structure_issues
from ddtp_surface_language import issues
from ddtp_package_flags import blocked_revisions

ROOT=Path(__file__).resolve().parent
TEXT={'r-cran-ks': ('Kärnutjämning', ' Kärnutjämnare för univariata och multivariata data med omfattande stöd för\n visualisering och val av bandbredd, bland annat för tätheter,\n täthetsderivator, kumulativa fördelningar, klustring, klassificering,\n täthetsryggar, signifikanta modala regioner och hypotestester med två\n stickprov. Chacon & Duong (2018) <doi:10.1201/9780429485572>.', 'Compared smoothing methods and statistical terms.'), 'r-cran-ncmeta': ('Enkel metadatahantering för NetCDF', ' Extraherar metadata från NetCDF-datakällor, som kan vara filer, filhandtag\n eller servrar. Paketet bygger vidare på funktionerna på lägre nivå i\n RNetCDF och ger en enhetlig uppsättning funktioner som alla returnerar\n dataramar. Det inför begreppen grid, axis och source, som är meningsfulla\n men saknar formella definitioner i NetCDF-biblioteket\n <https://www.unidata.ucar.edu/software/netcdf>. RNetCDF motsvarar själva\n biblioteket med enbart begreppen variables, dimensions och attributes.', 'Preserved named NetCDF concepts and RNetCDF identifiers.'), 'r-cran-plot3d': ('GNU R-verktyg för att visa flerdimensionella data', ' Funktioner för att visa två- och tredimensionella data, bland annat med\n perspektivdiagram, snittdiagram, ytdiagram och spridningsdiagram.\n Innehåller datauppsättningar från oceanografin.', 'Compared the four plot types.'), 'ruby-net-ssh': ('Ruby-implementation av SSH-protokollet', ' Net::SSH är en implementation av SSH-protokollet helt i Ruby. Med den kan\n du skriva program som via SSH startar och samverkar med processer på\n fjärrservrar.', 'Compared SSH process invocation and interaction.'), 'r-cran-rsample': ('Allmän infrastruktur för omsampling i GNU R', ' Klasser och funktioner för att skapa och sammanfatta olika typer av\n omsamplingsobjekt, till exempel för bootstrap och korsvalidering.\n .\n En omsampling definieras som resultatet av att dela en datauppsättning\n i två delar. Vid bootstrap dras till exempel ett stickprov med\n återläggning från ursprungsdata. Den andra delen innehåller de observationer\n som inte ingick i bootstrapstickprovet. Korsvalidering är en annan typ av\n omsampling.', 'Corrected sampling with replacement and complementary observations.'), 'r-cran-themis': ('Ytterligare receptsteg för obalanserade data', ' En datauppsättning med olika antal fall i klasserna sägs vara obalanserad.\n Många modeller presterar sämre på obalanserade data. En datauppsättning kan\n balanseras genom att öka antalet fall i minoritetsklassen med SMOTE 2011\n <doi:10.48550/arXiv.1106.1813>, BorderlineSMOTE 2005\n <doi:10.1007/11538059_91> och ADASYN 2008. Alternativt kan antalet fall i\n majoritetsklassen minskas med NearMiss 2003\n <https://www.site.uottawa.ca/~nat/Workshop2003/jzhang.pdf> eller borttagning\n av Tomek-länkar 1976.', 'Preserved algorithm names, dates and references.'), 'elpa-company': ('Modulärt ramverk för komplettering i Emacs-buffertar', ' Company är ett ramverk för textkomplettering i Emacs. Namnet står för\n ”complete anything”. Det använder utbytbara bak- och framändar för att\n hämta och visa förslag på kompletteringar.', 'Translated pluggable front and back ends.'), 'r-cran-intervals': ('GNU R-verktyg för punkter och intervall', ' Detta GNU R-paket tillhandahåller verktyg för att arbeta med och jämföra\n mängder av punkter och intervall.\n .\n Paketet intervals definierar två S4-klasser som representerar samlingar av\n intervall över heltalen (Z) eller de reella talen (R). En instans av endera\n klassen består av en matris med två kolumner för ändpunkterna samt\n ytterligare fält som beskriver om ändpunkterna ingår och om intervallen ska\n tolkas över Z eller R.', 'Compared interval endpoints, closure and numeric domains.'), 'libsearpc1t64': ('Delat bibliotek för Searpc-ramverket', ' Searpc är ett enkelt RPC-ramverk för C som bygger på GObject-systemet.\n Searpc hanterar serialisering och deserialisering av RPC, medan\n användarna själva hanterar transporten.\n .\n Detta paket innehåller det delade biblioteket för Searpc.', 'Restored the C language and distinguished transport from serialization.')}

def main():
 batch=ROOT/'DDTP-archive-yeager-reviewed-733.json'
 with (ROOT/'.ddtp-archive-yeager-submit.lock').open('a') as lock:
  fcntl.flock(lock,fcntl.LOCK_EX)
  assert not batch.exists()
  old={r['package']:r for r in json.loads((ROOT/'DDTP-archive-yeager-reviewed-527.json').read_text())}
  journal=[json.loads(l) for l in (ROOT/'DDTP-archive-yeager-submissions.jsonl').read_text().splitlines()]
  blocked=blocked_revisions()
  rows=[]
  for n,(short,long,note) in TEXT.items():
   r=old[n]; digest=candidate_sha(r)
   assert (n,r['source_sha256'],digest) in blocked
   assert not any(j['package']==n and j.get('candidate_sha256')==digest and j['status'] in ('attempt_started','saved_verified') for j in journal)
   row=dict(r,candidate_short=short,candidate_long=long,review_stage='yeager_local',
       review_note=note,language_checked=True,second_pass_checked=False,advisory_only=True)
   validate(row)
   assert not structure_issues(row['original_long'],row['candidate_long'])
   assert not issues(row)
   rows.append(row)
  with tempfile.TemporaryDirectory() as tmp:
   stage=Path(tmp)/batch.name
   write_json(stage,rows)
   subprocess.run([sys.executable,str(ROOT/'ddtp_alla_granskningar.py'),str(stage)],check=True,cwd=ROOT)
   qa=json.loads(stage.with_name(stage.stem+'-alla-granskningar.json').read_text())
   assert qa['batch_sha256']==hashlib.sha256(stage.read_bytes()).hexdigest()
   assert qa['all_five_reports_current']==len(rows) and not qa['lint_errors']
   with (ROOT/'.ddtp-independent-evidence.lock').open('a') as elock:
    fcntl.flock(elock,fcntl.LOCK_EX)
    ep=ROOT/'DDTP-separate-language-reviews.json'
    ev=json.loads(ep.read_text())
    for r in rows:
     prev=next(e for e in ev if e['package']==r['package'])
     assert prev['candidate_sha256']==candidate_sha(old[r['package']])
     with (ROOT/'DDTP-language-review-replacements.jsonl').open('a') as history:
      history.write(json.dumps(prev,ensure_ascii=False)+'\n')
     prev.update(batch=batch.name,candidate_sha256=candidate_sha(r),
       review_method='local_assistant_source_comparison',review_note=r['review_note'])
    write_json(ep,ev)
    for p in [x for x in Path(tmp).iterdir() if x!=stage]+[stage]:
     fd,temp=tempfile.mkstemp(dir=ROOT,prefix='.'+p.name+'.')
     os.close(fd);shutil.copyfile(p,temp);os.replace(temp,ROOT/p.name)
 print('Staged',len(rows),'corrected translations')
if __name__=='__main__':main()
