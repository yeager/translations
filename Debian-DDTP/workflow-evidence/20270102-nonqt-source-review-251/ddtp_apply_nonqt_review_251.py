#!/usr/bin/env python3
"""Apply pinned local source-review corrections, preserving the original long text."""
import hashlib,json,subprocess,sys,time
from pathlib import Path
from ddtp_offline_review import ROOT,SPOOL,connect
from ddtp_queue_correct_worker import sha,candidate_sha
from ddtp_current_description_index import package_index
from ddtp_signed_published_sources import signed_pairs
from ddtp_send_parallel import validate
from ddtp_structure_gate import structure_issues
from ddtp_surface_language import issues
from ddtp_advisory_triage import triage
from ddtp_comparison_locks import comparison_group_lock
from ddtp_package_flags import flag

TEXT={'libcfitsio-dev': ('Bibliotek för in- och utmatning av FITS-filer – utvecklingsfiler', 'Corrected FITS input/output and Fortran wrappers.'), 'r-cran-acepack': ('Paket för regressionstransformationer i GNU R', 'Clarified regression transformations.'), 'libavalon-framework-java': ('Gemensamt ramverk för Java-serverprogram', 'Corrected framework interfaces and best practices.'), 'libunistring-dev': ('Unicode-strängbibliotek för C – utvecklingsfiler', 'Clarified Unicode string functions.'), 'libva-dev': ('Videoaccelerations-API (VA API) för Linux – utvecklingsfiler', 'Corrected video acceleration terminology.'), 'gir1.2-gegl-0.4': ('GObject-introspektionsdata för Generic Graphics Library', 'Clarified GEGL design and introspection.'), 'gnuplot-nox': ('Kommandoradsdrivet interaktivt diagramprogram – paket utan X', 'Corrected plotting and fitting terminology.'), 'libcompiler-libs-ocaml-dev': ('OCaml-kompilatorbibliotek – utvecklingsfiler', 'Clarified OCaml compiler development files.')}
PINNED={'libcfitsio-dev': ('e29023f9f511f386934c60a100fbacbccca11788201168e2c2f65f988f382324', 'd17afacca6bfe389f3eaa512aeeea3f4ddb22a091a75bc10df0fea3a51a25ed1'), 'r-cran-acepack': ('f18f2456054e37d38a426063299ba68543386c04f781506d42e13edb38e417e9', 'c936d10f0a56d4c9b50dfa09ae94737c53c3617cc783bb830f8b7697f4261986'), 'libavalon-framework-java': ('337fa272d450c87941691cada7973e48ecc6dcf617f49b293dd1048a502565d6', 'fc9aaafbc3932e0707ff8177e6c14147e90ee798539c08900f05e1d9db28a679'), 'libunistring-dev': ('68b79f796fe4aeb13165681d740f45073e146b9b41c75935288fe8e6e0541734', '1bc04cbf535eff179eec23670e7a705b1fc6f57e90702ecad531c4386a9ef913'), 'libva-dev': ('5a54a9a67352c73ac22d40aaa12c14fcef9353b54f9ade95463efe63f997f73d', '4ca4fedd4acdab7085ef0df8e70c01449f4d183ced568e4dd00ce02e044019b4'), 'gir1.2-gegl-0.4': ('d10acb7204d6ce83934ac00a0babc7a613a21763c06e7eaa58f43a4d7be23fa8', 'a9036a1793cbd9c3cd0787505c8349e543f75c81418fe4b316d32b09ecd5bf90'), 'gnuplot-nox': ('588a53002c582b8ba3dd6a9686eab2e87ceef19fec371b366ae67c5e97812d2b', '87563567e43d54c50c95e494f2749e3f01d8e5cd80072eca4a5737733055cf49'), 'libcompiler-libs-ocaml-dev': ('4976bf89dbe0d0d0581feb7a45a51b1cdc72a69af51f00f19274689e6884c5e9', '81e5a66e45e5d951806f26a75e70473565b6c7869690cc2fd2a993c5af3c4a95')}
LONGS={'libcfitsio-dev': ' FITS (Flexible Image Transport System) är ett dataformat som används mest i\n astronomi. cfitsio är ett bibliotek för ANSI C-rutiner för att läsa och skriva\n FITS-datafiler. En uppsättning omslagsrutiner som kan anropas från Fortran ingår\n också för att underlätta Fortran programmerare.\n .\n Detta paket innehåller vad du behöver för att kompilera källkod som använder\n detta bibliotek i din egen kod.', 'r-cran-acepack': ' Detta paket tillhandahåller funktionerna ace() och avas() för GNU R, som kan\n användas för att välja regressionstransformationer.', 'libavalon-framework-java': ' Avalon-ramverket består av gränssnitt som definierar samband mellan allmänt\n använda applikationskomponenter, tillämpning av etablerade designmönster och flera\n lättviktiga hjälpimplementationer av de generiska komponenterna.', 'libunistring-dev': ' Biblioteket libunistring implementerar Unicode-strängar i kodningarna UTF-8,\n UTF-16 och UTF-32, tillsammans med funktioner för Unicode-tecken, såsom\n teckennamn, klassificeringar och egenskaper. Det innehåller också funktioner\n för strängbearbetning, bland annat formaterad utmatning, bredd, ord- och\n radbrytning, normalisering, normalisering av skiftläge och reguljära uttryck.\n .\n Detta paket innehåller de utvecklingsfiler som behövs för att kompilera och\n länka mot libunistring, samt dokumentationen i Info- och HTML-format.', 'libva-dev': ' Video Acceleration API (VA API) är ett bibliotek ("libVA") och API-specifikation som möjliggör och ger tillgång till hårdvaruacceleration med grafikhårdvara (GPU) för videobehandling på Linux och UNIX-baserade operativsystem.\n Accelererad bearbetning inkluderar videoavkodning, videokodning, blandning av underbilder och rendering. Specifikationen var ursprungligen utformad av Intel\n för dess GMA (Graphics Media Accelerator) serie av GPU:er, API är dock\n inte begränsad till GPU eller Intel-specifik hårdvara, eftersom andra hårdvara\n och tillverkare kan också fritt använda detta API för hårdvaruaccelererad\n videoavkodning.\n .\n Detta paket tillhandahåller utvecklingsmiljön för libva.', 'gir1.2-gegl-0.4': ' GEGL (Generic Graphics Library) är en grafbaserad bildbehandlingsram.\n .\n GEGL utformades ursprungligen för att möta GIMP:s behov av en ny\n kompositions- och bearbetningskärna. Kärnan är utformad för att ha minimala\n beroenden och ett enkelt väldefinierat API.\n .\n Detta paket innehåller introspektionsdata för biblioteket.\n .\n De kan användas av paket med GIRepository-formatet för att generera dynamiska\n bindningar.', 'gnuplot-nox': ' Gnuplot är en bärbar kommandoradsdriven interaktivt verktyg för att rita data och funktioner som stöder många utdataformat, inklusive drivrutiner för många\n skrivare, (La)TeX, (x)fig, Postscript, och så vidare. X11-utmatningen är\n förpackad i gnuplot-x11. Qt-utmatningen är förpackad i gnuplot-qt.\n .\n Datafiler och självdefinierade funktioner kan manipuleras av det interna\n C-liknande språket. Kan utföra utjämning, anpassning av splines, eller icke-linjär anpassning, och kan arbeta med komplexa tal.\n .\n Detta paket är för att arbeta utan en X-server.', 'libcompiler-libs-ocaml-dev': ' OCaml är ett funktionellt, statiskt typat programmeringsspråk från\n ML-familjen, som erbjuder ett kraftfullt modulsystem som utökar standard ML\n och ett funktionsrikt, klassbaserat objektsystem.\n .\n Detta paket innehåller utvecklingsfilerna i kompilatorbiblioteket.'}
REPLACEMENTS={}

def main():
 idx=package_index();signed=signed_pairs();db=connect()
 try:
  from ddtp_build_debian_fallback import INDEX,descriptions
  from ddtp_signed_published_sources import canonical
  wanted={json.loads(r[0])['description_md5'] for n,(src,c) in PINNED.items()
          for r in db.execute('select item from jobs where package=? and source=? and candidate=?',(n,src,c))}
  signed_english={}
  for path in (INDEX/'Translation-en.xz',INDEX/'Translation-contrib-en.xz'):
   for md5,pkg,lines in descriptions(path):
    if md5 not in wanted or not lines[0].startswith('Description-en: '):continue
    short,long=lines[0].split(': ',1)[1],'\n'.join(lines[1:])
    if hashlib.md5((short+'\n'+long+'\n').encode()).hexdigest()==md5:
     signed_english[md5]=(canonical(short),canonical(long))
  jobs=[]
  for name,(short,note) in TEXT.items():
   source,old=PINNED[name]
   row=db.execute("select item from jobs where package=? and source=? and candidate=? and status='local_compared'",(name,source,old)).fetchone()
   assert row,(name,'revision changed')
   item=json.loads(row[0]);md5=item['description_md5']
   assert md5 in idx.get(name,set()) and md5 not in signed
   assert signed_english.get(md5)==(canonical(item['original_short']),canonical(item['original_long']))
   assert sha(item['original_short'],item['original_long'])==source and candidate_sha(item)==old
   import textwrap
   long=LONGS[name]
   for oldtext,newtext in REPLACEMENTS.get(name,[]):
    assert oldtext in long,(name,oldtext)
    long=long.replace(oldtext,newtext)

   import textwrap
   long='\n'.join('\n'.join(textwrap.wrap(line,79,initial_indent='',subsequent_indent=' ',break_on_hyphens=False)) if len(line)>80 else line for line in long.split('\n'))
   revised=dict(item,candidate_short=short,candidate_long=long,language_checked=True,second_pass_checked=False,advisory_only=True)
   validate(revised)
   assert not structure_issues(item['original_long'],revised['candidate_long'])
   assert not issues(revised) and not triage(revised)['issues'],(name,issues(revised),triage(revised)['issues'])
   new=candidate_sha(revised);assert new!=old
   jobs.append((name,source,old,new,revised,note))
  raw=(json.dumps([r[4] for r in jobs],ensure_ascii=False,indent=2)+'\n').encode()
  batch=SPOOL/('batch-'+hashlib.sha256(raw).hexdigest()[:20]+'.json')
  if not batch.exists():batch.write_bytes(raw)
  subprocess.run([sys.executable,str(ROOT/'ddtp_alla_granskningar.py'),str(batch)],cwd=ROOT,check=True)
  qa=json.loads(batch.with_name(batch.stem+'-alla-granskningar.json').read_text())
  assert qa['batch_sha256']==hashlib.sha256(raw).hexdigest()
  checks={r['package']:r for r in qa['rows']}
  for name,source,old,new,item,note in jobs:
   q=checks[name];assert q['source_sha256']==source and q['candidate_sha256']==new
   assert q['all_five_reports_current'] and not q['lint_errors']
  locks=[(0,('yeager',n,s,o),i) for n,s,o,_,i,_ in jobs]
  with comparison_group_lock(locks,'yeager') as locked:
   assert len(locked)==len(jobs),'Revision locked'
   with db:
    for name,source,old,new,item,note in jobs:
     row=db.execute("select release from jobs where package=? and source=? and candidate=? and status='local_compared'",(name,source,old)).fetchone()
     assert row
     existing=db.execute('select status,evidence from jobs where package=? and source=? and candidate=?',(name,source,new)).fetchone()
     assert not existing or existing[0]=='superseded',(name,existing and existing[0])
     flag(name,'source_comparison',note,source,old)
     assert db.execute("update jobs set status='superseded',retry=0 where package=? and source=? and candidate=? and status='local_compared'",(name,source,old)).rowcount==1
     ev=dict(package=name,source_sha256=source,candidate_sha256=new,status='local_assistant_compared',
       compared_at=time.time(),independent_account_review=False,manual_note=note,item=item,
       qa_report=str(batch.with_name(batch.stem+'-alla-granskningar.json')),previous_candidate_sha256=old)
     if existing:
      ev['prior_revision_evidence']=json.loads(existing[1] or '{}')
      assert db.execute("update jobs set status='assistant_compared',item=?,evidence=?,retry=0 where package=? and source=? and candidate=? and status='superseded'",
       (json.dumps(item,ensure_ascii=False),json.dumps(ev,ensure_ascii=False),name,source,new)).rowcount==1
     else:
      db.execute("insert into jobs(package,source,candidate,rank,release,item,status,evidence,retry) values(?,?,?,?,?,?,'assistant_compared',?,0)",
       (name,source,new,item['popcon_rank'],row[0],json.dumps(item,ensure_ascii=False),json.dumps(ev,ensure_ascii=False)))
  evidence=dict(batch=batch.name,batch_sha256=hashlib.sha256(raw).hexdigest(),rows=[
   dict(package=n,source_sha256=s,previous_candidate_sha256=o,candidate_sha256=c,manual_note=note,
    independent_account_review=False,live_submission=False) for n,s,o,c,_,note in jobs])
  (ROOT/'DDTP-nonqt-review-251.json').write_text(json.dumps(evidence,ensure_ascii=False,indent=2)+'\n')
  print('Requeued',len(jobs),'exact revisions for separate local comparison')
 finally:db.close()
if __name__=='__main__':main()
