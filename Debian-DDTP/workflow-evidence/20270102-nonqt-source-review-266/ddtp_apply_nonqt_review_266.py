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

TEXT={'python3-jupyterlab-widgets': ('Interaktiva komponenter – JupyterLab-tillägg (Python 3)', 'Corrected JupyterLab extension and model input terminology.'), 'r-cran-blme': ('Bayesianska linjära modeller med blandade effekter', 'Corrected Bayesian mixed-effects and maximum a posteriori terminology.'), 'node-fortawesome-fontawesome-free': ('Ramverket för ikoniskt teckensnitt, CSS och SVG', 'Corrected icon framework wording.'), 'r-cran-brobdingnag': ('Mycket stora tal i R', 'Clarified representation of real numbers.'), 'r-cran-ggfortify': ('Verktyg för visualisering av statistiska analysresultat', 'Corrected plotting interface terminology.'), 'python3-cleo': ('Skapa snygga och testbara kommandoradsgränssnitt', 'Corrected wrapper and component wording.'), 'libset-infinite-perl': ('Modul för mängder av intervall', 'Clarified interval sets and intersections.'), 'libtest-fatal-perl': ('Modul för testning av kod med undantag', 'Clarified default export and exception testing.')}
PINNED={'python3-jupyterlab-widgets': ('f49c2507a8caa75d2bb83845f3e584ef6d63f133137c132bf263ec2ed0719344', '9b36e843a52af9fb7f4759f3226b3dd2d7c9fe170183f6b0b90ec131c823fc30'), 'r-cran-blme': ('956a04909f9a2ddc5d8ab0e4cbb10896b1ade496e33f57898385ce1a51bd9316', 'e82f495714e45ed937f95886d5a2c0e0bf70747578f1a19baf06ea1bb3595009'), 'node-fortawesome-fontawesome-free': ('ca7309dacfe42966d22daa2cd9a706c6f2179e504cfcd272cc13b5339ebd7e89', '707592567f771e3724eddc9fbef6bf640582c9c45afc88e542743e86c7179c87'), 'r-cran-brobdingnag': ('38688f01bf684d8609980b3daaafb3dfeea63f189a74a5be50fa0f89055cfa6d', 'b91d03316f43d4dee416a0cabab6f1a893aebed8c24f470e4683b0090c67602c'), 'r-cran-ggfortify': ('380dbd0f91f87e7a7f1d126d9a2788abf29bf71e335d1660e739715fae6432ce', 'd77344d39549a3f0d93a10f2a762bd58a64612476e8f95a156c11c1fb939d7e4'), 'python3-cleo': ('d4e347af80d1373ec21d21b584835979539551a9aac3647c6e65ab2f4f0801e6', 'b75a4dc6d23200bb7a9398cbf19fcb64257dbe8502e27d159519fd0a0449001e'), 'libset-infinite-perl': ('01b235973909072d58f078cb859dddee2d5848d1931600c93f348b7d7ca792f3', '047ea5d4c549e4c18652951dc6b6c0f83cbed8553b5fb08ae36c354b765dda4b'), 'libtest-fatal-perl': ('4b803df4abfdae1c7a37ae63c9389b8efc820ca9ce38ec49dc5806dd4efc09dc', 'e3d740442baac779de96c2b4a2adbf0cd1bf55923dbea9ce6a6b908ec250dcee')}
LONGS={'python3-jupyterlab-widgets': ' Anteckningsböcker får liv när interaktiva komponenter används. Lärandet\n blir en uppslukande och rolig upplevelse. Forskare kan enkelt se hur ändrade\n indata till en modell påverkar resultaten.\n .\n Detta paket innehåller JupyterLabs tillägg på serversidan som en Python\n 3-modul som kan installeras via den körbara modulen jupyterlab.labextensions.', 'r-cran-blme': " Skattning med maximum a posteriori för linjära och generaliserade linjära\n modeller med blandade effekter i en bayesiansk kontext, med metoderna från\n Chung et al. (2013) <doi:10.1007/s11336-013-9328-2>. Utökar paketet\n 'lme4' (Bates, Maechler, Bolker och Walker (2015)\n <doi:10.18637/jss.v067.i01>).", 'node-fortawesome-fontawesome-free': ' Font Awesome är internets ikonbibliotek och verktygslåda, som används av\n miljontals formgivare, utvecklare och innehållsskapare.\n .\n Detta paket tillhandahåller Font Awesome-ikoner i olika format.', 'r-cran-brobdingnag': ' Mycket stora tal i R. Reella tal lagras med sina naturliga logaritmer,\n tillsammans med en logisk flagga som anger tecken. Funktionalitet för\n komplexa tal tillhandahålls också. Paketet innehåller en vinjett med en\n stegvis introduktion till användning av S4-metoder.', 'r-cran-ggfortify': " Enhetliga ritverktyg för vanligt förekommande statistiska analyser, såsom\n GLM, tidsserier, PCA-familjer, klustring och överlevnadsanalys. Paketet\n erbjuder ett enda gränssnitt för att rita dessa analysresultat och skapa\n diagram i en enhetlig stil med hjälp av 'ggplot2'.", 'python3-cleo': ' Cleo är huvudsakligen ett omslag på högre nivå för CliKit, så många av\n komponenterna och verktygen kommer därifrån. Se dess dokumentation för\n mer information.\n .\n Detta paket installerar biblioteket för Python 3.', 'libset-infinite-perl': ' Set::Infinite är en modul för mängdlära för oändliga mängder.\n .\n Den fungerar med reella tal, heltal och objekt.\n .\n När modulen används med datum tillhandahåller den schemakontroller\n (snitt), unioner och oändliga upprepningar.', 'libtest-fatal-perl': ' Test::Fatal är ett alternativ till det populära Test::Exception. Det gör\n mycket mindre men bör ge större flexibilitet vid testning av kod som\n kastar undantag, med ungefär lika mycket kod att skriva.\n .\n Som standard exporterar det en rutin, exception.'}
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
  (ROOT/'DDTP-nonqt-review-266.json').write_text(json.dumps(evidence,ensure_ascii=False,indent=2)+'\n')
  print('Requeued',len(jobs),'exact revisions for separate local comparison')
 finally:db.close()
if __name__=='__main__':main()
