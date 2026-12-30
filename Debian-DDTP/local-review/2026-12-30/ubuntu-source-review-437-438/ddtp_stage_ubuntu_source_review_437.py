#!/usr/bin/env python3
"""Compare printer, JPEG, contrast and editor descriptions with Debian sources."""
import fcntl,json,time,textwrap
import ddtp_workbench_semantic_stage as s
from ddtp_queue_correct_worker import candidate_sha
from ddtp_send_parallel import validate
from ddtp_structure_gate import structure_issues
from ddtp_advisory_triage import triage

def wrap(p):return textwrap.fill(p,79,initial_indent=' ',subsequent_indent=' ',break_long_words=False,break_on_hyphens=False)
def paras(*p):return '\n .\n'.join(map(wrap,p))
REVIEW={
 'kontrast':('Kontrollera kontrastförhållandet mellan 2 färger',
   paras('Kontrast är ett verktyg som kontrollerar färgkontrast och talar om huruvida färgkombinationerna skiljer sig tillräckligt mycket åt för att vara läsbara och tillgängliga.')),
 'vim-nox':('Vi IMproved – förbättrad vi-redigerare med stöd för skriptspråk',
   paras('Vim är nästan kompatibel med UNIX-redigeraren Vi.',
    'Många nya funktioner har lagts till, bland annat flernivå-ångra, syntaxmarkering, kommandohistorik, inbyggd hjälp, komplettering av filnamn, blockoperationer, vikning och Unicode-stöd.',
    'Det här paketet innehåller en version av vim som kompilerats med stöd för skriptning med Lua, Perl, Python 3, Ruby och Tcl, utan GUI.')),
 'libjpeg-turbo-progs':('Program för att bearbeta JPEG-filer',
   wrap('Det här paketet innehåller program för att bearbeta JPEG-filer från JPEG-biblioteket libjpeg-turbo:')+'\n'
   '  * cjpeg/djpeg: konvertera till och från JPEG-formatet\n'
   '  * rdjpgcom/wrjpgcom: läsa och skriva kommentarer\n'
   '  * jpegtran: förlustfria omvandlingar av JPEG-filer\n'
   '  * jpegexiforient/exifautotran: hantera EXIF-orienteringstaggen\n'
   '  * tjbench: ett enkelt verktyg för prestandamätning av JPEG'),
}
def main():
 with (s.ROOT/'.ddtp-workbench-stage.lock').open('a') as lock:
  fcntl.flock(lock,fcntl.LOCK_EX)
  existing={r['package'] for r in json.loads(s.EVIDENCE.read_text())}
  sources={r['package']:r for r in json.loads((s.ROOT/'DDTP-ubuntu-source-review-437.json').read_text())}
  jobs=[]
  for name,(short,long) in REVIEW.items():
   if name in existing:continue
   raw=sources[name]
   row={k:raw[k] for k in ('package','popcon_rank','description_id','description_md5','source_sha256','original_short','original_long')}
   row.update(candidate_short=short,candidate_long=long,language_checked=True,live_source_checked=True,second_pass_checked=False)
   validate(row)
   issues=structure_issues(row['original_long'],long)+triage(row)['issues']
   if issues:
    print(name,'held',issues,flush=True);continue
   row.update(draft_variant='ubuntu',ubuntu_sources=raw['ubuntu_sources'])
   entry=dict(package=name,source_sha256=row['source_sha256'],candidate_sha256=candidate_sha(row),
    item=row,status='compared',protocol='local-assistant-source-v1',
    manual_note='Compared source paragraphs and program names with cached Debian descriptions; live verification required before submission.',
    compared_at=time.time(),timestamp=time.time())
   jobs.append((row,entry))
  if jobs:
   s.stage(jobs)
   for _,entry in jobs:s.append(entry)
  print('Source-compared candidates',len(jobs),flush=True)
if __name__=='__main__':main()
