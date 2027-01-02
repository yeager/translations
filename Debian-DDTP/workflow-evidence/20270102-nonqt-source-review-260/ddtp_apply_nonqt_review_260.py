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

TEXT={'node-d3-brush': ('Välj ett en- eller tvådimensionellt område med mus eller pekinmatning', 'Corrected brushing and D3 module terminology.'), 'node-d3-chord': ('Visualisera relationer eller flöden i nätverk', 'Clarified circular relationship visualization.'), 'node-d3-drag': ('Dra och släpp SVG, HTML eller Canvas med mus eller pekinmatning', 'Corrected drag behavior and selections.'), 'node-d3-force': ('Kraftriktad graflayout med numerisk Verlet-integration av hastighet', 'Clarified velocity Verlet integration.'), 'python3-zope.schema': ('Tillägg till zope.interface för att definiera datascheman', 'Corrected schema fields and optional requirements.'), 'libservlet-api-java': ('Java Servlet API', 'Corrected servlet and request/response terminology.'), 'r-cran-mapproj': ('Kartprojektioner', 'Clarified coordinate conversion.'), 'libgoocanvas-2.0-9': ('Canvas-komponent för GTK+ – delat bibliotek', 'Corrected GooCanvas model/view terminology.')}
PINNED={'node-d3-brush': ('2d10285ab72c5e6b47665e149f1d04db4d98901bb2128f4301cae25de82ffd7e', '3ea0346ac2aa6dee49c6edc682cf321ffbe25318b2c2a280e425f30c6f616a3b'), 'node-d3-chord': ('2c28abe0c7a5922582d92686c0694dc245124c83f5b0cc0d896b11a8abe969a7', 'b58da488f2ae0c77ecf522282be0efcc8b36aecf2fd653221b6cf8ffbc4ca560'), 'node-d3-drag': ('b959b79e923574a5cd1f03d38ab7ba350fb5ee158cb04f835f8546b9e9ed4b81', '8e284107bfba894c31abcb7787b2e01263ee0f5e89293ae3db36604d60b2a359'), 'node-d3-force': ('b949898bf81d0e05e7dbf12e8c6ede1966bc19740f13c404c06d7cbb04966a4a', '8ae1129ecfab72aa6ab7eb0e346cb4cefa27cb81b46ea25e411ba44f3d4148f2'), 'python3-zope.schema': ('9e0bcc2ed96ab9fb637b45b713ccd0dc4c0feed40112d6fffa3978429b56b4df', 'ac7a51fce9606ec1c1cc9db1c18a23faeee3e0f07d8056615a47cd6f4de35605'), 'libservlet-api-java': ('5e6a60c47497e23f462a7915fb95d65dad8063d5f3cd82c2682b522ebc36d7d9', 'bc4b6f0f0120972709b398b9b00128be458dbee0cde1f22fb5f98a78058a46ee'), 'r-cran-mapproj': ('f29b8332983d058ea3a3c0f567f87e2ab50c8ad8ccb85fe6130b16b83dafd711', '7110722b0e4eb516ef2907f46935c45ab312211e33d2ddca9295298ba2823f88'), 'libgoocanvas-2.0-9': ('dfcca5dd6d735539777b1c65cf4b808f0fea053ab2c023f2f2f3a08990c72b66', '50bceacd43ea3353c17baa393934b1711211a38da235f8230a70108113708b43')}
LONGS={'node-d3-brush': ' Markering innebär att interaktivt ange ett valt en- eller tvådimensionellt\n område med en pekgest, till exempel genom att klicka och dra med musen.\n .\n Modulen d3-brush implementerar markering med mus- och pekhändelser via SVG.\n .\n Node.js är en händelsebaserad JavaScript-motor för serversidan.', 'node-d3-chord': ' Denna modul kan användas för att visualisera relationer eller nätverksflöde\n med en estetiskt tilltalande cirkulär layout.\n .\n Node.js är en händelsebaserad server-side JavaScript-motor.', 'node-d3-drag': ' Dra och släpp är en populär och lättlärd pekgest. Flytta pekaren till ett\n objekt, tryck och håll för att gripa tag i det, dra objektet till en ny\n plats och släpp.\n .\n D3:s dragbeteende ger en enkel men flexibel abstraktion för att möjliggöra\n dra och släpp på urval. Modulen d3-drag kan till exempel underlätta\n interaktion med en kraftriktad graf eller en simulering av kolliderande\n cirklar.\n .\n Node.js är en händelsebaserad JavaScript-motor för serversidan.', 'node-d3-force': ' Denna modul implementerar en numerisk integrator enligt velocity Verlet\n för att simulera fysiska krafter på partiklar.\n .\n Node.js är en händelsebaserad JavaScript-motor för serversidan.', 'python3-zope.schema': ' Scheman utökar begreppet gränssnitt till detaljerade beskrivningar av attribut\n (men inte metoder). Varje schema är ett gränssnitt och anger de offentliga\n fälten för ett objekt. Ett *fält* motsvarar ungefär ett attribut för ett\n Python-objekt. Men ett fält ger utrymme för åtminstone en titel och en\n beskrivning. Det kan också begränsa dess värde och tillhandahålla en\n valideringsmetod. Dessutom kan du välja att ange egenskaper som att dess värde är skrivskyddat eller att fältet inte är obligatoriskt.\n .\n Det här är Python 3-versionen.', 'libservlet-api-java': ' Servlet API är Java-plattformens teknik för interaktion med webben.\n Servlets tillhandahåller en komponentbaserad, plattformsoberoende metod\n för att bygga webbapplikationer som genererar dynamiskt innehåll.\n En behållare hanterar servlets, som interagerar med webbklienter genom\n förfrågningar och svar.', 'r-cran-mapproj': ' Konverterar latitud och longitud till projicerade koordinater.', 'libgoocanvas-2.0-9': ' GooCanvas är en grafisk komponent för GTK+ som använder Cairos 2D-bibliotek\n för ritning. Den har en uppdelning mellan modell och vy och använder gränssnitt för\n canvasobjekt och vyer, så att du enkelt kan förvandla alla programobjekt till\n canvasobjekt.\n .\n Paketet innehåller det delade biblioteket.'}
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
  (ROOT/'DDTP-nonqt-review-260.json').write_text(json.dumps(evidence,ensure_ascii=False,indent=2)+'\n')
  print('Requeued',len(jobs),'exact revisions for separate local comparison')
 finally:db.close()
if __name__=='__main__':main()
