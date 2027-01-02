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

TEXT={'cage': ('Kioskkompositör för Wayland', 'Corrected kiosk compositor and application scope grammar.'), 'libdate-tz3': ('Datum- och tidsbibliotek baserat på C++-headern <chrono>', 'Preserved C++ chrono header and date-tz name.'), 'r-cran-rdpack': ('GNU R för att uppdatera och hantera Rd-dokumentationsobjekt', 'Clarified Rd macros and document manipulation.'), 'libxml-libxslt-perl': ('Perl-gränssnitt till GNOME-biblioteket libxslt', 'Corrected XSLT module and engine terminology.'), 'r-cran-sandwich': ('GNU R-paket för modellrobusta skattningar av standardfel', 'Clarified robust standard-error estimators.'), 'fonts-lohit-beng-bengali': ('Lohit TrueType-teckensnitt för bengaliska', 'Corrected Bengali language wording.'), 'libdata-uniqid-perl': ('Perl-tillägg för att enkelt skapa unika identifierare', 'Clarified unique identifiers and Base62 encoding.'), 'python3-isodate': ('ISO 8601-tolk och formaterare för datum, tid och varaktighet (Python 3)', 'Corrected ISO 8601 parsing and formatting title.')}
PINNED={'cage': ('23a89b0ca654d5b39dc8bc21baf805141aa8a2ef3428843eb488c4a7c5463f10', 'bfcad0d67ee38ce52055587c6e45582751cb898f288a94d55e9c5fe3ff38a40e'), 'libdate-tz3': ('2d4fa61272b2e11b432eafd4bde84f15cb4589b649da203ab6ae35e8ea4ba9f7', '3fa7d5fe5992d902341a4b26586f400da23014bdf9198fcf038578c1af076ecc'), 'r-cran-rdpack': ('6cfc80394f55529448004f70553e70bf5d83e65de5435def5a646669ce4f6dbf', '21e5b8277d954e1d2a094703d3fa74c22754697a81265a35fcec51c3c12bce9b'), 'libxml-libxslt-perl': ('895bb39c456a87fdbfa2839accb114d7d9e51ad7888fe131e5d1f36bd4063580', '4ad1c405a3e234b87fabffa3ca9b99648ac2457cdb86dd07696dbd080c8e8dbd'), 'r-cran-sandwich': ('f724ffe70b392311c8c3b6bbfdab29da9a5ee084d744bbdcb5992c4e8f3e4db5', '5a1b29a5bd35538896a3c8ca9b27bb37a1d75817d9269f9d114514df6efff794'), 'fonts-lohit-beng-bengali': ('bee41c35b7cd3326d808427ea0441f811637763a347877e99eccb6c7320f8894', '7fbdc86349519e34d945c1eff247bee1ab84bb4160db9a867fad61f66f28d183'), 'libdata-uniqid-perl': ('67616d79b5d215647f6bc60d89fc6fbb7700d378a67db0a74d9ba096c94c3e92', '47149373d01bb706b221581d71acb78d37d695c4fb5591b821b2dcc13c892b14'), 'python3-isodate': ('abca0cb59cc6a7bde56a4da911c1d436a1280de95f34169c189c0229e791e449', 'ca89f77885753fe7fd2ec23b9279800297b952a819bb864a8fb6447de1926096')}
LONGS={'cage': ' Cage är en kioskkompositör för Wayland. En kiosk är en fönsterhanterare\n i X11 eller en kompositör i Wayland som utformats för en\n användarupplevelse där interaktion och aktiviteter utanför det\n körande programmets område förhindras. En kioskkompositör visar alltså\n ett enda maximerat program åt gången och hindrar användaren från att\n interagera med något annat än programmet.', 'libdate-tz3': ' howardhinnant-date utökar <chrono> med kalendrar och tidszoner, med\n fokus på sömlös integrering med det befintliga <chrono>-biblioteket,\n typsäkerhet, prestanda och användarvänlighet.\n .\n Detta paket innehåller biblioteket date-tz.', 'r-cran-rdpack': ' Funktioner för hantering av R-dokumentationsobjekt, däribland\n reprompt() och ereprompt() för att uppdatera Rd-dokumentation för\n funktioner, metoder och klasser. Det innehåller Rd-makron för citering\n och import av referenser från bibtex-filer för användning i Rd-filer och\n roxygen2-kommentarer, Rd-makron för att utvärdera och infoga bitar av\n R-kod och deras resultat eller skapa grafik direkt samt många funktioner\n för att hantera referenser och Rd-filer.', 'libxml-libxslt-perl': ' XML::LibXSLT är en XSLT-modul för Perl, baserad på GNOME-biblioteket\n libxslt, som är en snabb XSLT-motor med stöd för XSLT 1.0.\n .\n XSLT är ett XML-baserat språk för XML-transformationer. Mer information\n finns på http://www.w3.org/TR/xslt.', 'r-cran-sandwich': ' Detta paket innehåller modellrobusta skattare av standardfel för\n tidsserier och longitudinella data.', 'fonts-lohit-beng-bengali': ' Detta paket innehåller Lohit TrueType-teckensnitt för bengaliska, som\n främst används i den indiska delstaten Bengalen.', 'libdata-uniqid-perl': ' Data::Uniqid tillhandahåller tre enkla rutiner för att skapa unika\n identifierare. De kodas med Base62 så att de blir korta och smidiga,\n till exempel för användning som en del av en URL.', 'python3-isodate': ' Denna Python 3-modul implementerar tolkning och formatering av datum,\n tider och varaktigheter enligt ISO 8601.'}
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
  (ROOT/'DDTP-nonqt-review-220.json').write_text(json.dumps(evidence,ensure_ascii=False,indent=2)+'\n')
  print('Requeued',len(jobs),'exact revisions for separate local comparison')
 finally:db.close()
if __name__=='__main__':main()
