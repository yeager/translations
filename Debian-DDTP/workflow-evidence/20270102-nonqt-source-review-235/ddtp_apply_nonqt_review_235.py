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

TEXT={'libchm1': ('Bibliotek för hantering av Microsoft CHM-filer', 'Clarified read-only CHM support and archive terminology.'), 'libfile-libmagic-perl': ('Perl-gränssnitt till libmagic för att bestämma filtyp', 'Corrected libmagic interface and author attribution.'), 'libfop-java': ('XML-formaterare styrd av XSL Formatting Objects (XSL-FO) – bibliotek', 'Clarified FOP formatting trees and output formats.'), 'libgmobile-common': ('Gemensamma filer för gmobile-biblioteket', 'Preserved hwdb and udev rule names.'), 'libsoftware-license-perl': ('Modul med mallar för programvarulicenser', 'Clarified templated license references.'), 'libgphoto2-dev': ('Digitalkamerabiblioteket gphoto2 (utvecklingsfiler)', 'Corrected camera protocols and development files.'), 'occt-misc': ('Diverse filer för delade bibliotek i OCCT CAE-plattformen', 'Clarified OCCT resource and simulation platform wording.'), 'fonts-lobster': ('Fet, smal skrivstil med många ligaturer och alternativa tecken', 'Corrected ligature and terminal glyph terminology.')}
PINNED={'libchm1': ('7c58bdc56e86426adf333ebb48be34138d0bdfd01b59fec12b8932581c070276', 'b925d7e82a9fa9f6221d713ec88d528149ee6e20bc7f1fd68d3f18e7d871e261'), 'libfile-libmagic-perl': ('9464d17c813c57d62e6fc2aef825e49f060cd5c71eddb76c43bf4ebdc016ef36', 'b7311a7e878e8508fe4f90bd92be0a58b123d4b3545970d031866e9181826686'), 'libfop-java': ('419838ace49d86ff534ea6e8d8eeba4783ed585f88f42eaa07a158807870c456', 'f6867a2ade84f7119c2954f9bb045bbcc725a5f3b3bfa639b0a9a52af72a7710'), 'libgmobile-common': ('c00f323231df0060153008c003a32eeaa54c3a510abfd3673555600d4abd02af', 'e39b3278ddd81ee0364c3b0c7735688f22f79ab563defb7a3d530603b9b4df85'), 'libsoftware-license-perl': ('9a16869921895f85b5ca9f71f09ab1055bed4811c8e76e2dd14a385c52caa5b1', '796bd9b9951cfa96e55350a5e3eb8211771da3cf1e980dd5480c630dbffa9d87'), 'libgphoto2-dev': ('763d2ed35d41c12f870a94e3a3a02e1f0a8d96bbc609c9a8e3d7bdf8a16e91ad', 'bead2d6bbc9f5b767e38c5370004119399168ef44928865306857f02f122f336'), 'occt-misc': ('4fb8eff2987d8b7b4dc1b878691a028e4ee75279fa06f91775fb278f4c697902', '57636163f20081eda7a3b3da9c26cc695ed51dcbb3725efcab2a1b44b83eb1da'), 'fonts-lobster': ('b2dd5be1ab4fa2a91061d06b2216e6cfa753a662c359a31fa178a525e855d32a', '9046b9f6ba2e400a58f2d55f419e679cf2dcd93b2bf16eb846a38517b2d58959')}
LONGS={'libchm1': ' Det är ett mycket enkelt bibliotek men räcker för att hantera alla\n CHM-filer. Biblioteket har för närvarande inget stöd för skrivning.\n .\n CHM-filer används på Microsoft Windows för att lagra\n programdokumentation, nästan alltid i form av HTML med vissa\n icke-standardiserade egenheter. CHM-filer är en form av arkiv som\n kallas InfoTech Storage Format (ITSF) och innehåller vissa specialfiler\n för att implementera funktioner i CHM-visaren.', 'libfile-libmagic-perl': ' Modulen File::LibMagic är ett enkelt Perl-gränssnitt till libmagic från\n paketet file-4.x eller file-5.x av Christos Zoulas\n (ftp://ftp.astron.com/pub/file/).\n .\n Libmagic är ett bibliotek för att upptäcka filtyper och fungerar som\n file(1).', 'libfop-java': ' FOP är ett Java-program som läser ett träd av formateringsobjekt och\n omvandlar det till många olika utdataformat, däribland AFP, PCL, PDF,\n PNG, PostScript, RTF, TIFF och oformaterad text, eller visar resultatet\n på skärmen.\n .\n Trädet med formateringsobjekt kan vara ett XML-dokument som skapas av\n en XSLT-motor som xalan, eller överföras i minnet som ett DOM-dokument\n eller, när det gäller xalan, SAX-händelser.\n .\n Detta paket innehåller FOP:s jar-fil.', 'libgmobile-common': ' gmobile är ett bibliotek med hjälpkomponenter för mobilrelaterade\n funktioner i GLib-baserade projekt.\n .\n Paketet innehåller gemensamma filer som hwdb och udev-regler.', 'libsoftware-license-perl': ' Software::License är en Perl-modul som används av olika verktyg för att\n bygga, installera och distribuera moduler och som ger ett enkelt sätt\n att hänvisa till vanliga fria programvarulicenser och licenser för\n öppen källkod.', 'libgphoto2-dev': ' Biblioteket gphoto2 kan användas av program för att komma åt olika\n digitalkameramodeller via standardprotokoll som USB Mass Storage och\n PTP eller via tillverkarspecifika protokoll.\n .\n Detta paket innehåller utvecklingsfilerna.', 'occt-misc': ' Open CASCADE Technology är en programvarusvit för 3D-yt- och\n solidmodellering, visualisering, datautbyte och snabb\n programutveckling. Det är en utmärkt plattform för utveckling av\n program för numerisk simulering, däribland CAD/CAM/CAE, AEC och GIS,\n samt PDM-program.\n .\n Detta paket innehåller resursfiler.', 'fonts-lobster': ' Skönheten i verkligt handritade bokstäver ligger i att den som ritar\n dem diskret ändrar deras form så att de ansluter till nästa bokstav.\n Sådana sammanlänkade bokstavspar kallas ”ligaturer”. För att ge ett\n mjukt handskrivet utseende innehåller Lobster-teckensnittet därför\n många ligaturer samt slutformer, alltså glyfer som används i slutet av\n ord.'}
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
  (ROOT/'DDTP-nonqt-review-235.json').write_text(json.dumps(evidence,ensure_ascii=False,indent=2)+'\n')
  print('Requeued',len(jobs),'exact revisions for separate local comparison')
 finally:db.close()
if __name__=='__main__':main()
