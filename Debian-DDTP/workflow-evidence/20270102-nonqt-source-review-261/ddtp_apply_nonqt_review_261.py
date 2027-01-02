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

TEXT={'libfelix-framework-java': ('Delprojektet Felix Framework', 'Corrected OSGi implementation terminology.'), 'libsoundio2': ('Plattformsoberoende bibliotek för ljudinmatning och ljudutmatning', 'Clarified audio backend and memory exhaustion.'), 'r-cran-maxlik': ('Maximum likelihood-skattning och relaterade verktyg', 'Corrected maximum likelihood estimation terminology.'), 'python3-setuptools-scm': ('Paket för versionshantering med SCM-taggar för Python 3', 'Clarified SCM metadata and file discovery.'), 'libgd-dev': ('GD Graphics Library – utvecklingsversion', 'Clarified graphics library development files.'), 'python3-flufl.bounce': ('Identifiering av studsande e-postmeddelanden (Python 3)', 'Corrected email bounce parsing terminology.'), 'kalgebra-common': ('Gemensamma filer för kalgebra och kalgebramobile', 'Corrected shared files and MathML.'), 'mcomix': ('Bildvisare för serietidningar med GTK+', 'Corrected fork, archive and viewer terminology.')}
PINNED={'libfelix-framework-java': ('800afd4ce8f12791cd481100032852878463ad7b67bac61e3596f3b2a1aacc1e', 'a5581c40d0c9bc1f68302f4276a2d3c13b77546c05d86af5ccbcd575a13b8a65'), 'libsoundio2': ('c9fa17e6a2a647366be20493bd3bd4bd3f21f0818c622084af08d0a31f0c8581', '8edddb9a475933aa9a99d66bf2a987f9801171e1ae9f5bd4938bb97e89702ef9'), 'r-cran-maxlik': ('57b64c0ca77068359b3ebae7c87069bd8041c84f187d3ce7a92440a2343b0858', '654f36bc94cfcb8356a03b92e4ccda08ce4ac125073c360870bb556c02170464'), 'python3-setuptools-scm': ('4f43cbac53da5a948e062aa5cd1442082ab21a5d69a6310ca47ef58ab63eb448', 'afccb4aa04a1575b97f355aad7b6c163eba8ab01a446b53956520efd73fe2c30'), 'libgd-dev': ('5d699da4fa2aa4098f9af42f19ce564822f6bbe790ad3265c362fa7492c1a06f', 'e4d2a300d5f356c22a57894890a3b594e99eaceba9b04ea590addd352d9f9070'), 'python3-flufl.bounce': ('f18c2d9059ab4811867626727ea640575225ec4cc663e0fe296d0b4df9efcc90', 'dce317c7e554509567b9f4c15c8f4dc249ba72d6112e0a322a99d935720b60a5'), 'kalgebra-common': ('d60987bc07c58addff037b6b9d92d831ac3f90cd2ba5da4fbde708e33039a928', '39d687782d7303f340d29eb8b254cf07733261ec8a7b70f4def02dab26eb3dfc'), 'mcomix': ('aade8efd1144041c840d932907ccb2d960a0d9c780031b85fb3db8899cf0bde1', 'b4619a13950c0129f0de17f52a76ba72653fca804883c95090cc438d967afe44')}
LONGS={'libfelix-framework-java': ' Delprojektet Felix Framework är en implementation av specifikationen för OSGi R4.2:s\n kärnramverk.', 'libsoundio2': ' libsoundio är en lätt abstraktion över olika ljuddrivrutiner. Det\n tillhandahåller ett väldokumenterat API som fungerar konsekvent oavsett\n ljuddrivrutinen som den ansluter till. Det utför ingen buffring eller\n bearbetning för din räkning, och ger i stället direkt tillgång till det\n underliggande gränssnittet.\n .\n libsoundio är lämplig för spel, musikspelare, digitala ljudarbetsstationer och\n olika verktyg.\n .\n libsoundio är utformat för att vara robust och hanterar även slut på minne korrekt.\n .\n Paketet innehåller det delade biblioteket.', 'r-cran-maxlik': ' Funktioner för maximum likelihood-skattning (ML), icke-linjär optimering\n och relaterade verktyg. Den innehåller ett enhetligt sätt att anropa olika\n optimerare, och klasser och metoder för att hantera resultaten ur ett maximum likelihood-perspektiv. Den innehåller också ett antal bekvämlighetsverktyg för\n att testa och utveckla dina egna modeller.', 'python3-setuptools-scm': ' setuptools-scm hanterar Python-paketens versioner i SCM-metadata. Den hanterar även filsökare för de SCM som stöds.\n .\n Detta paket installerar biblioteket för Python 3.', 'libgd-dev': ' GD är ett grafikbibliotek. Det låter program snabbt rita bilder med linjer,\n bågar, text och flera färger, klippa och klistra från andra bilder, fylla\n sammanhängande ytor och skriva resultatet till en PNG-fil. Det är särskilt\n användbart i webbprogram, där PNG är ett av de format som de flesta webbläsare\n godtar för inbäddade bilder.\n .\n Detta är den fullständiga utvecklingsversionen av biblioteket.', 'python3-flufl.bounce': ' Detta bibliotek tillhandahåller en uppsättning heuristiker och ett API för att\n upptäcka de ursprungliga e-postadresser som ett returmeddelande\n gäller. Många förekommande format stöds, liksom VERP och RFC 3464\n (DSN).\n .\n Detta är Python 3-versionen av paketet.', 'kalgebra-common': ' KAlgebra är en algebraisk grafräknare med stöd för 3D-grafik och\n MathML-markupspråk och innehåller filer som behövs för både fullständiga och\n mobila versioner.\n .\n Paketet är en del av KDE:s utbildningsmodul.', 'mcomix': ' MComix är en användarvänlig, anpassningsbar bildvisare. Den är speciellt\n utformad för att hantera serietidningar, men fungerar också som en allmän bildvisare. Den läser bilder i ZIP, RAR, 7Zip eller TAR-arkiv samt enkla\n bildfiler. Den är skriven i Python och använder GTK+ genom PyGObject-bindningar, och körs på både Linux och Windows.\n .\n MComix är en avknoppning av Comix-projektet och syftar till att lägga till\n felrättningar och stabilitetsförbättringar efter att Comix-utvecklingen\n avstannade i slutet av 2009.'}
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
  (ROOT/'DDTP-nonqt-review-261.json').write_text(json.dumps(evidence,ensure_ascii=False,indent=2)+'\n')
  print('Requeued',len(jobs),'exact revisions for separate local comparison')
 finally:db.close()
if __name__=='__main__':main()
