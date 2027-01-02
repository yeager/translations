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

TEXT={'aspell-ru': ('Rysk ordbok för Aspell', 'Corrected dictionary grammar and source wordlist.'), 'spyder': ('Python-IDE med många funktioner', 'Clarified Spyder application and plugin names.'), 'r-cran-cardata': ('GNU R-paket med datamängder för Companion to Applied Regression', 'Preserved cardata and book title instead of translating package name.'), 'r-cran-pbkrtest': ('GNU R-paket för tester av linjära modeller med blandade effekter', 'Clarified parametric bootstrap and mixed-effects tests.'), 'ispanish': ('Spansk ordbok för ispell', 'Preserved dictionary authors and spellchecker name.'), 'r-cran-car': ('GNU R Companion to Applied Regression av John Fox', 'Clarified regression diagnostics and book title.'), 'fcitx5-mozc': ('Mozc-motor för fcitx5 – klient för Mozc-inmatningsmetoden', 'Corrected input method framework and client terminology.'), 'libaom-dev': ('AV1-videokodekbibliotek – utvecklingsfiler', 'Clarified AV1 reference implementation and development files.')}
PINNED={'aspell-ru': ('83d36209f6073d9bffbb1dd54a35ff63c890b0412f82fec5058b93645d078044', '62fb4960ce8f823254d3c442cf20a3c6dcbd57d1a53d947023cb232ace508a8e'), 'spyder': ('ae58d93db6773716f6083918997058cc4a1143a5ecd366181acd49024f29ae79', 'ccf8f61415555f995b6fe635c705b17cef994388a1824aa45c454e94fe33032c'), 'r-cran-cardata': ('1f7d2007f7ab7d5454542259dc686a531718375ecdf42397c16be2df3d4dbdee', '3cb71dab4e1962aa6a9f1d73610f8629f967687b04e2b44efa54e2551464ec62'), 'r-cran-pbkrtest': ('36ab955c8547ccefec866a852ef723d765fb6c9172fca2a1fd5afdea8f7494a9', '97f968b27d7e2db6e496908edc38ffcfd72d907a4a21efbabf6dbb046d7464f7'), 'ispanish': ('591b61be5d0d1e1ebdb2cf2d5ca5504f84f8f0de495655fbdd4f5a9372c28433', '5cd839f8bebe68a15014439576cbba1a5d4a062279d5f254e343b938e3f445cd'), 'r-cran-car': ('58cf686b94453791c9ab0350d84227248761239cf3053d14fedddf952fc00b48', 'ecbab6dfb528e886808d98b4dfe59e9279669dc5af407f8ee7fd3c330f1c2e05'), 'fcitx5-mozc': ('97a61b3b7b1fd487c35a36cce1c2ce4d3d2d71f731d47b74492f8ad2ce5b499d', '24a91299ced26c0b17c002d0be05b7b7b09a5d447f632b435c7c685cc60f8f0c'), 'libaom-dev': ('d8233e8afb558d35b235eafba8827649ff0fead140529e236fdbe85920a8c4a4', 'dfbe39000e79d52e19e8c5fcf7c88b79c4584f3e154b4722dec9d4d44c013cce')}
LONGS={'aspell-ru': ' Den här ordboken innehåller ryska ordlistor för stavningskontrollen\n Aspell, som för närvarande stöds av GNOME-program.\n .\n Ordlistan genereras från Ispells ordlista.', 'spyder': ' Spyder är en kraftfull interaktiv utvecklingsmiljö för Python med\n många funktioner och möjligheter, däribland avancerad redigering med\n verktygstips och komplettering, markering av problem, interaktiv\n testning, felsökning och introspektion, en inbyggd konsol (IPython)\n med grafikstöd och mycket mer.\n .\n Detta paket innehåller programmet.\n .\n Ett insticksprogram finns för närvarande i Debian, spyder-unittest i\n paketet python3-spyder-unittest.', 'r-cran-cardata': ' Paketet cardata tillhandahåller datamängder som hör till J. Fox och\n S. Weisbergs An R Companion to Applied Regression, tredje upplagan,\n Sage (kommande).', 'r-cran-pbkrtest': ' Paketet pbkrtest tillhandahåller parametrisk bootstrap och\n Kenward-Rogers-test för linjära modeller med blandade effekter, som i\n paketet lme4.', 'ispanish': ' Detta är den spanska ordboken för användning med stavningskontrollen\n ispell. Den har sammanställts av Santiago Rodriguez och Jesus Carretero.', 'r-cran-car': ' Detta paket hör till J. Fox, An R and S-PLUS Companion to Applied\n Regression, Sage, 2002. Paketet innehåller främst funktioner för\n tillämpad regression, linjära modeller och generaliserade linjära\n modeller, med tonvikt på regressionsdiagnostik, särskilt grafiska\n diagnostiska metoder. Det innehåller också några hjälpfunktioner.', 'fcitx5-mozc': ' Detta är mozc-motorn för fcitx version 5. Fcitx är ett ramverk med stöd\n för tillägg för inmatningsmetoder. Det ger ett gränssnitt för att mata\n in tecken från olika skriftsystem i program med hjälp av olika\n mappningssystem.\n .\n Det erbjuder en modern och behaglig upplevelse med intuitiva grafiska\n konfigurationsverktyg, anpassningsbara teman och mappningstabeller.\n Det är modulärt och utbyggbart, med IM-moduler för GTK+ 2/3 och Qt4,\n stöd för gränssnitt baserade på Fbterm, ren Xlib, GTK+ eller KDE samt\n ett utvecklarvänligt API.\n .\n fcitx5-mozc tillhandahåller klientdelen av inmatningsmetoden Mozc.', 'libaom-dev': ' AOMedia Video 1 (AV1) är ett öppet och royaltyfritt format för\n videokodning, optimerat för internet och efterföljare till VP9. aom är\n referensimplementationen av kodaren och avkodaren som publiceras av\n Alliance for Open Media.\n .\n Detta paket innehåller utvecklingsfilerna.'}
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
  (ROOT/'DDTP-nonqt-review-223.json').write_text(json.dumps(evidence,ensure_ascii=False,indent=2)+'\n')
  print('Requeued',len(jobs),'exact revisions for separate local comparison')
 finally:db.close()
if __name__=='__main__':main()
