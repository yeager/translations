#!/usr/bin/env python3
"""Prepare local advisory revisions of separately compared signed-memory drafts."""
import hashlib,json,textwrap,time
from pathlib import Path
from ddtp_build_debian_fallback import ROOT,INDEX,verify_indexes,descriptions
from ddtp_current_description_index import package_index
from ddtp_exact_signed_reuse import english_index
from ddtp_queue_correct_worker import sha,candidate_sha
from ddtp_structure_gate import structure_issues
from ddtp_surface_language import issues
from ddtp_advisory_triage import triage
from ddtp_send_parallel import validate

def digest(raw):return hashlib.sha256(raw).hexdigest()
def wrapped(paras):
 return '\n .\n'.join(textwrap.fill(p,79,initial_indent=' ',subsequent_indent=' ',break_long_words=False,break_on_hyphens=False) for p in paras)

def main():
 verify_indexes()
 path=ROOT/'DDTP-exact-signed-reuse-002.json'
 rows={r['package']:r for r in json.loads(path.read_text())}
 english=english_index(r for f in ('Translation-en.xz','Translation-contrib-en.xz') for r in descriptions(INDEX/f))
 current=package_index()
 fixes={
 'proda':('Multipel sekvensalignering av proteinsekvenser',
  ['ProDA är ett system för automatisk identifiering och alignering av homologa regioner i samlingar av proteiner med godtycklig domänarkitektur. Givet en uppsättning oalignerade sekvenser identifierar ProDA alla homologa regioner som förekommer i en eller flera sekvenser och returnerar en samling lokala multipla aligneringar för dessa regioner.'],
  'Alignment means alignering, and arbitrary domain architectures does not specify a count.'),
 'ctn':('Central Test Node, en DICOM-implementation för medicinsk avbildning',
  ['DICOM är standarden för lagring, märkning och nätverksöverföring av bilder. Den används ofta för medicinsk avbildning. Programvaran Central Test Node (CTN) implementerar denna standard.',
   'Det här paketet innehåller den binära filen och konfigurationsfilerna för körning av CTN.'],
  'Runtime refers to execution rather than real-time operation.'),
 'xorg':(rows['xorg']['candidate_short'],None,'A comfortable X experience means a smooth, usable X environment.'),
 'tmispell-voikko':('Ispell-kompatibelt gränssnitt som använder Voikko för stavningskontroll',None,'Use an interface description for wrapper.'),
 'hmmer':('Profilerade dolda Markov-modeller för proteinsekvensanalys',
  ['HMMER implementerar metoder med dolda Markov-modeller baserade på profiler för känsliga sökningar i biologiska sekvensdatabaser med multipla sekvensaligneringar som frågor.',
   'Med en multipel sekvensalignering som indata bygger HMMER en statistisk modell som kallas en dold Markov-modell. Den kan sedan användas som fråga i en sekvensdatabas för att hitta och/eller alignera ytterligare homologer i sekvensfamiljen.'],
  'Remove duplicate alignment wording and clarify the profile model.'),
 '7kaa':(rows['7kaa']['candidate_short'],None,'Free refers to the freely licensed version, not its price.'),
 'r-cran-sem':(rows['r-cran-sem']['candidate_short'],
  ['GNU R-paket som tillhandahåller funktioner för anpassning av allmänna linjära strukturella ekvationsmodeller (med observerade och latenta variabler) med RAM-metoden, och för anpassning av strukturella ekvationer i modeller med observerade variabler genom tvåstegsmetoden för minsta kvadrat.'],
  'Remove duplicated modeller and clarify two-stage least squares.'),
 'mlterm-tools':('Flerspråkig terminal – ytterligare verktyg',None,'Arabic shaping refers to contextual character shaping.'),
 'liblsan0-ppc64-cross':('LeakSanitizer – detektor för minnesläckor vid körning',None,'Runtime refers to a library used at execution time.'),
 }
 out=[]
 for n,(short,paras,note) in fixes.items():
  r=rows[n];md=r['description_md5']
  assert md in current.get(n,set()) and english[md]==(r['original_short'],r['original_long'])
  assert sha(r['original_short'],r['original_long'])==r['source_sha256'] and candidate_sha(r)==r['candidate_sha256']
  long=wrapped(paras) if paras else r['candidate_long']
  if n=='xorg': long=long.replace('en avkopplande X-upplevelse','en smidig X-miljö')
  if n=='tmispell-voikko': long=long.replace('ett Ispell-omslag som tillhandahåller ett Ispell-liknande','ett program som tillhandahåller ett Ispell-liknande')
  if n=='7kaa': long=long.replace('Ett gratis Seven','En fri version av Seven').replace('kommer att bidra','bidrar').replace('Seven\n Kingdoms','Seven Kingdoms')
  if n=='mlterm-tools': long=long.replace('arabisk utformning','kontextberoende arabisk teckenformning')
  if n=='liblsan0-ppc64-cross': long=long.replace('körningstid','körning')
  long=wrapped([' '.join(p.split()) for p in long.split('\n .\n')])
  revised=dict(r,candidate_short=short,candidate_long=long,language_checked=True,second_pass_checked=False,advisory_only=True)
  prior=revised.pop('reuse_sources')
  revised.update(previous_reuse_sources=prior,previous_candidate_sha256=r['candidate_sha256'],review_note=note)
  revised['candidate_sha256']=candidate_sha(revised)
  assert revised['candidate_sha256']!=r['candidate_sha256'],n
  validate(revised)
  assert not structure_issues(r['original_long'],long),(n,structure_issues(r['original_long'],long))
  assert not issues(revised) and not triage(revised)['issues'],(n,issues(revised),triage(revised)['issues'])
  out.append(revised)
 dest=ROOT/'DDTP-exact-signed-reuse-corrections-002-v2.json'
 with dest.open('x') as f:json.dump(out,f,ensure_ascii=False,indent=2);f.write('\n')
 print('Prepared',len(out),'local advisory corrections. No live action.')
if __name__=='__main__':main()
