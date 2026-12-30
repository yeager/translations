#!/usr/bin/env python3
"""Source-compared corrections for common compression and database libraries."""
import fcntl
import json
import textwrap
import time
from ddtp_workbench_semantic_stage import ROOT, LOG, complete_records, stage, source_held
from ddtp_package_flags import flag
from ddtp_queue_correct_worker import candidate_sha, sha
from ddtp_send_parallel import validate
from ddtp_structure_gate import structure_issues
from ddtp_surface_language import issues
from ddtp_current_submitted_revisions import current_submitted_index

TEXT = {
 'fonts-texgyre': ('OpenType-typsnitt baserade på URW:s typsnitt', [
  'TeX Gyre-projektet följer efter Latin Modern-projektet och syftar till att tillhandahålla en rik samling tecken med diakritiska tecken för att täcka så många latinskt baserade skriftsystem som möjligt.',
  'Detta paket innehåller OpenType-varianten av dessa typsnitt. För stöd för TeX- och Type 1-typsnitt (PostScript) finns paketet tex-gyre.',
  'TeX-GYRE-samlingen består av sju typsnittsfamiljer:',
  'Typsnittsfamiljen TeX Gyre Adventor bygger på URW Gothic L (formgiven av Herb Lubalin och Tom Carnase).',
  'Typsnittsfamiljen TeX Gyre Bonum bygger på URW Bookman L (formgiven av Alexander Phemister).',
  'Typsnittet TeX Gyre Chorus bygger på URW Chancery L Medium Italic (formgivet av Hermann Zapf (ITC Zapf Chancery(R), 1979)).',
  'Typsnittsfamiljen TeX Gyre Cursor bygger på URW Nimbus Mono L (formgiven av Howard G. (Bud) Kettler 1955 för IBM).',
  'Typsnittsfamiljen TeX Gyre Heros bygger på URW Nimbus Sans L (framtagen av Max Miedinger tillsammans med Eduard Hoffmann).',
  'Typsnittsfamiljen TeX Gyre Pagella bygger på URW Palladio L (formgiven av Hermann Zapf).',
  'Typsnittsfamiljen TeX Gyre Schola bygger på URW Century Schoolbook L (formgiven av Morris Fuller Benton).',
  'TeX Gyre Termes bygger på URW Nimbus Roman No9 L (formgiven av Stanley Morison tillsammans med Starling Burgess och Victor Lardent).',
  'De fyra vanliga varianterna i varje familj har utökats kraftigt och innehåller nästan 1 200 glyfer vardera. Varje familj finns i formaten Adobe Type 1 och OpenType, och stöd för LaTeX (för användning med olika teckenkodningar) tillhandahålls. Vietnamesiska tecken lades till av Han The Thanh.'],
  'Compared all named font families, designers, formats, glyph counts and Vietnamese additions. Source itself says seven families but lists eight; preserved the source count.'),
 'wspanish': ('Spanska ord för ordboken i /usr/share/dict', [
  'Detta paket innehåller en alfabetisk lista över ett urval av spanska ord.',
  'Observera att ordlistan inte är avsedd att vara fullständig och att många ord saknar fullständiga böjningsformer.'],
  'Compared the dictionary path and incomplete word forms.')
}

def main():
 with (ROOT/'.ddtp-workbench-stage.lock').open('a') as lock:
  fcntl.flock(lock, fcntl.LOCK_EX)
  receipts,_ = current_submitted_index(ROOT)
  assert not any(n in receipts for n in TEXT), 'Owner correction required'
  latest={}
  for entry in complete_records(LOG):
   if entry.get('package') in TEXT and entry.get('item') and not entry.get('parent_sha256'):
    latest[entry['package']]=entry
  selected=[]
  for name,(short,paras,note) in TEXT.items():
   entry=latest[name]; old=entry['item']
   assert old.get('live_source_checked') and not source_held(old)
   assert sha(old['original_short'],old['original_long'])==old['source_sha256']
   assert candidate_sha(old)==entry['candidate_sha256']
   long='\n .\n'.join(textwrap.fill(p,79,initial_indent=' ',subsequent_indent=' ',
                break_long_words=False,break_on_hyphens=False) for p in paras)
   row=dict(old,candidate_short=short,candidate_long=long)
   validate(row)
   assert not structure_issues(row['original_long'],long) and not issues(row), name
   assert candidate_sha(row)!=candidate_sha(old)
   selected.append((row,dict(manual_note=note,compared_at=time.time())))
  for name in TEXT:
   old=latest[name]['item']
   flag(name,'manual_hold','Superseded source-compared grammar and terminology',
        old['source_sha256'],candidate_sha(old))
  stage(selected)
if __name__=='__main__':main()
