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

TEXT={'libnetcdf-dev': ('Skapande, åtkomst och delning av vetenskapliga data', 'Corrected NetCDF data access terminology.'), 'xfce4-genmon-plugin': ('Generell övervakare för Xfce4-panelen', 'Clarified panel monitoring plugin.'), 'libdate-calc-xs-perl': ('Perl-bibliotek för åtkomst till datum', 'Corrected date library grammar.'), 'libdom4j-java': ('Flexibelt XML-ramverk för Java', 'Preserved Java XML framework names.'), 'python3-h5py': ('Allmänt Python-gränssnitt till HDF5', 'Corrected HDF5 names, path syntax and array attributes.'), 'python3-pypandoc': ('Tunt gränssnitt till pandoc (Python 3.x)', 'Clarified Pandoc interface and markup languages.'), 'mpi-default-bin': ('Standardprogram för MPI-körning (metapaket)', 'Clarified MPI runtime dependency and alternatives.'), 'r-cran-gridextra': ('Tillägg till grid-paketet för GNU R', 'Clarified grid extension functions.')}
PINNED={'libnetcdf-dev': ('aee3eb250694b69d460684b957d4b0a83731022b82798bb54580b16032a08408', 'c17e17ba73c9a8b2de7a8df069916dc13a76f2d1d4da29c71429200d57ea5f40'), 'xfce4-genmon-plugin': ('44e4ccb8c1c8dbdacc74b9c456e691192c273e69a6423e117096b875caa7c17a', '60d24eb3f164acd05ae58667b98fdcbce8c9d881e2204e7c431901c22c44b3e6'), 'libdate-calc-xs-perl': ('ca9d2179ae8f5a1991738de2195d36760452cc2e93c3d85aa1f1258f01297b3c', '5c78d78e74c2c618c94abb64f6300c7f455272f55a7e466772c94dd6ed8d91f2'), 'libdom4j-java': ('24c181a592f71484884b8e749a3a17946727b83d97902557e00fb5b13b8be217', '974a92a39d1a2dead6c58eaf1ff1b312cef6a86d2d7cefa68980c2b8d0c90fef'), 'python3-h5py': ('42ea0c93f1c3a9f114579b730a3a9b9756fce09f13009ae2d9ec53c8c5180a1c', 'd0568b7bea71b0a3e4bec0d80cdfb86b8b62654221c5df53ed29d43ff7ddb107'), 'python3-pypandoc': ('7082cedf35a384418fe8ea03e936584e0a2e896e53ccb56f99ab548143a4bfc4', 'f7d596ae20a296a5280d5df2f3ce6b9586e99c8f0945eff7be966f172d3514a5'), 'mpi-default-bin': ('653e8f6276934ae21c2195e2057b00c9ee2027bbaa411eb548268dd1661a6898', 'd915549073b8573b5645eb9ec7394ef3baabe1063ee0475ff32be768714472e7'), 'r-cran-gridextra': ('dd7bebec451f98efe65360280c8e6527188e9734b82a47a273ac37e73038adb3', '9820e6221fedc62ac5ad31f0da43bba7cb89f0bc58e3820ecfb68d31e6796cf4')}
LONGS={'libnetcdf-dev': ' NetCDF (network Common Data Form) är en uppsättning gränssnitt för\n arrayorienterad dataåtkomst och en fritt distribuerad insamling av bibliotek för dataåtkomst för C, Fortran, C++, Java och andra språk. NetCDF-biblioteken\n stöder ett maskinoberoende format för att representera vetenskapliga data.\n Tillsammans stöder gränssnitten, biblioteken och formatet skapande, åtkomst och\n delning av vetenskapliga data.\n .\n Paketet tillhandahåller headerfiler.', 'xfce4-genmon-plugin': ' Detta insticksprogram startar upprepade gånger det angivna skriptet/programmet och\n visar dess utdata som en sträng i panelen. Det är användbart för periodisk\n statusövervakning.', 'libdate-calc-xs-perl': ' Date::Calc::XS är en C/XS-baserad implementering av Perl-modulen Date::Calc.\n Den samverkar med ett C-bibliotek för att tillhandahålla en mängd olika\n beräkningar baserade på den gregorianska kalendern. Det här paketet används\n aldrig direkt. Se dokumentationen för Date::Calc (libdate-calc-perl) för\n detaljerad information om användningen.', 'libdom4j-java': ' dom4j är ett bibliotek för att arbeta med XML, XPath och XSLT på\n Java-plattformen med hjälp av Java Collections Framework och med fullständigt stöd\n för DOM, SAX och JAXP.', 'python3-h5py': ' HDF5 för Python (h5py) är ett generellt Python-gränssnitt till biblioteket\n Hierarchical Data Format, version 5. HDF5 är ett mångsidigt, moget\n vetenskapligt programvarubibliotek utformat för snabb och flexibel lagring av\n enorma mängder data.\n .\n Ur en Python-programmerares perspektiv ger HDF5 ett robust sätt att lagra\n data, organiserat efter namn på ett trädliknande sätt. Du kan skapa\n datauppsättningar (arrayer på disk) hundratals gigabyte i storlek, och utföra\n in- och utmatning med slumpmässig åtkomst på önskade sektioner. Datauppsättningar är\n organiserade i en filsystemliknande hierarki med behållare som kallas\n "grupper", och nås med hjälp av den traditionella POSIX\n /path/to/resource-syntaxen.\n .\n H5py tillhandahåller ett enkelt, robust läs- och skrivgränssnitt till\n HDF5-data från Python. Befintliga Python- och NumPy-koncept används för\n gränssnittet. Datauppsättningar på disk representeras till exempel av en\n proxyklass som stöder skivning, och har dtype- och shape-attribut. HDF5-grupper\n presenteras med hjälp av en ordboksmetafor, indexerad efter namn.\n .\n Detta är ett enkelt beroendepaket som beror på serie- eller MPI-bygget av h5py\n och ger testdatafiler.', 'python3-pypandoc': ' pypandoc tillhandahåller ett Python-gränssnitt till pandoc, en universell\n dokumentkonverterare med stöd för de flesta märkspråk.\n .\n Detta paket innehåller Python 3.x-versionen av pypandoc.', 'mpi-default-bin': ' Detta metapaket är beroende av körningsprogrammen för den rekommenderade\n MPI-implementeringen för varje plattform, för närvarande Open MPI på alla\n plattformar där det finns, och MPICH på de andra. Paketet som detta beror på har alternativa länkar för mpirun och mpiexec.', 'r-cran-gridextra': ' Paketet gridExtra tillhandahåller flera högnivåfunktioner för att utöka\n paketet grid, som tillhandahåller en lågnivåinfrastruktur för grafik i R.'}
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
  (ROOT/'DDTP-nonqt-review-242.json').write_text(json.dumps(evidence,ensure_ascii=False,indent=2)+'\n')
  print('Requeued',len(jobs),'exact revisions for separate local comparison')
 finally:db.close()
if __name__=='__main__':main()
