#!/usr/bin/env python3
"""Compare the live English sources for fallback 073 and prepare Swedish drafts."""
import json,re,textwrap
from pathlib import Path
from ddtp_local_workbench import collapse,parts
from ddtp_queue_correct_worker import sha
from ddtp_send_parallel import validate
from ddtp_structure_gate import structure_issues
from ddtp_surface_language import issues
from ddtp_autonomous_intake import write_json
ROOT=Path(__file__).resolve().parent
HW1=('libhwloc ger en portabel abstraktion av moderna arkitekturers hierarkiska topologi '
     'över olika operativsystem, versioner och arkitekturer. Syftet är främst att hjälpa '
     'program för högpresterande beräkningar att samla in information om hårdvaran och '
     'sedan använda den på ett ändamålsenligt och effektivt sätt.')
HW2=('libhwloc ger en hierarkisk bild av datorn, dess NUMA-minnesnoder, processorsocklar, '
     'delade cacheminnen, kärnor och samtidig multitrådning. Det samlar också in olika '
     'egenskaper, exempelvis information om cache och minne.')
HW3=('libhwloc stöder äldre kärnor som saknar topologiinformation i sysfs. Det tar hänsyn '
     'till cpusets och processorer som är frånkopplade och har stöd för Kerrighed.')
SHORT={
 'libhwloc15':'Hierarkisk vy av datorn – delade bibliotek',
 'libhwloc-plugins':'Hierarkisk vy av datorn – insticksmoduler',
 'libhwloc-dev':'Hierarkisk vy av datorn – statiska bibliotek och headerfiler',
 'hwloc':'Hierarkisk vy av datorn – verktyg',
 'hwloc-nox':'Hierarkisk vy av datorn – verktyg utan X-stöd',
 'libhwloc-common':'Hierarkisk vy av datorn – gemensamma filer',
 'libhwloc-doc':'Hierarkisk vy av datorn – dokumentation',
 'libboost-graph-parallel-dev':'Generiska grafkomponenter och algoritmer i C++ (standardversion)',
 'libboost-graph-parallel1.92-dev':'Generiska grafkomponenter och algoritmer i C++',
 'python-mpi4py-doc':'Bindningar för MPI-standarden – dokumentation',
}
END={
 'libhwloc15':'Detta paket innehåller delade bibliotek.',
 'libhwloc-plugins':'Detta paket innehåller insticksmoduler som ger stöd för ytterligare identifiering. Här ingår stöd för PCI och libxml.',
 'libhwloc-dev':'Detta paket innehåller statiska bibliotek och headerfiler för utveckling.',
 'hwloc':'Detta paket innehåller verktyg för att visa datorns topologi (lstopo och hwloc-ls), hantera processormasker (hwloc-calc) och binda processer (hwloc-bind).',
 'hwloc-nox':'Detta paket innehåller verktyg för att visa datorns topologi (lstopo och hwloc-ls, utan X-stöd), hantera processormasker (hwloc-calc) och binda processer (hwloc-bind).',
 'libhwloc-common':'Detta paket innehåller XML-DTD:n för lstopos XML-utdata.',
 'libhwloc-doc':'Detta paket innehåller dokumentation.',
}
BOOST=('Parallel Boost Graph Library är en utökning av Boost Graph Library (BGL) för '
       'parallella och distribuerade beräkningar. Det erbjuder distribuerade grafer och '
       'grafalgoritmer för grovkornig parallellism samt parallella algoritmer för finkornig '
       'parallellism, samtidigt som gränssnitten från det sekventiella BGL bevaras. Kod som '
       'skrivits för sekventiellt BGL bör vara enkel att parallellisera med parallellt BGL.')
def translated(name,source):
 p=parts(source)
 if name in END:
  assert len(p)==4 and ('libhwloc provides' in p[1]) and ('sysfs' in p[2])
  assert ('Hardware Locality (hwloc)' in p[0] or 'libhwloc provides' in p[0])
  first=HW1.replace('libhwloc','Hardware Locality (hwloc)',1) if 'Hardware Locality (hwloc)' in p[0] else HW1
  return [first,HW2,HW3,END[name]]
 if name.startswith('libboost-graph-parallel'):
  assert 'Parallel Boost Graph Library' in p[1]
  out=['Detta paket ingår i samlingen Boost C++ Libraries.',BOOST]
  if len(p)==3:
   assert 'dependency package' in p[2]
   out.append("Detta beroendepaket beror på Debians standardversion av Boost, för närvarande 1.92.")
  return out
 if name=='python-mpi4py-doc':
  assert len(p)==3 and 'single-segment buffer interface' in p[1]
  return [
   'MPI för Python (mpi4py) tillhandahåller bindningar för standarden Message Passing Interface (MPI) för programspråket Python och låter Python-program använda flera processorer.',
   'mpi4py bygger på specifikationerna MPI-1 och MPI-2 och har ett objektorienterat gränssnitt som nära följer C++-bindningarna för MPI-2. Det stöder punkt-till-punkt-kommunikation (sändning och mottagning) och kollektiv kommunikation (sändning till alla) av Python-objekt som kan serialiseras med pickle. Det stöder också optimerad kommunikation av Python-objekt med ett buffertgränssnitt för ett enda segment, exempelvis NumPy-arrayer och inbyggda bytes-, sträng- och arrayobjekt.',
   'Detta paket innehåller användarhandboken i HTML-format.']
 raise ValueError(name)
def main():
 drafts={r['package']:r for r in json.loads((ROOT/'DDTP-debian-fallback-073-utkast.json').read_text())}
 live=[json.loads(s) for s in (ROOT/'DDTP-popcon-fallback-073-live-preflight.jsonl').read_text().splitlines() if s.strip()]
 out=[]
 for r in live:
  name=r['package']
  if r['status']!='language_review' or name not in SHORT: continue
  d=drafts[name]
  assert r['description_md5']==d['description_md5']
  assert collapse(r['original_short'])==collapse(d['original_short'])
  assert parts(r['original_long'])==list(map(collapse,d['original_paragraphs']))
  assert sha(r['original_short'],r['original_long'])==r['source_sha256']
  paras=translated(name,r['original_long'])
  long='\n .\n'.join(textwrap.fill(p,75,initial_indent=' ',subsequent_indent=' ',break_on_hyphens=False) for p in paras)
  if name=='libhwloc-plugins':
   long=long[:long.rfind('\n .\n')]+('\n .\n Detta paket innehåller insticksmoduler för ytterligare identifiering.\n'
                                    '  - Stöd för PCI\n  - Stöd för libxml')
  item=dict(r,candidate_short=SHORT[name],candidate_long=long,language_checked=True,
    second_pass_checked=True,live_source_checked=True,review_stage='yeager_local',
    review_note='Assistant source comparison and Swedish terminology review. No human attestation.')
  validate(item)
  assert not structure_issues(r['original_long'],long),(name,structure_issues(r['original_long'],long))
  assert not issues(item),(name,issues(item))
  out.append(item)
 if not out: raise ValueError('No live-matched sources')
 write_json(ROOT/'DDTP-ranked-curated-fallback-073.json',out)
 print('Source-compared live drafts:',len(out))
if __name__=='__main__':main()
