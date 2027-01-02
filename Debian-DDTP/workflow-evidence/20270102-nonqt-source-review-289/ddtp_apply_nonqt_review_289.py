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

TEXT={'libalsaplayer0': ('Insticksmodulbibliotek för alsaplayer', 'Corrected plugin interface library.'), 'netsurf-gtk': ('Liten webbläsare med CSS-stöd för GTK', 'Clarified HTML rendering and resource use.'), 'texworks': ('Miljö för att skriva TeX-dokument (LaTeX, ConTeXt med flera)', 'Corrected TeX editor and typesetting terminology.'), 'camlp5': ('Förprocessor och formatterare för OCaml – klassisk version', 'Corrected OCaml preprocessing and formatting.'), 'sdcc': ('C-kompilator för små enheter', 'Corrected assemblers and linkers.'), 'fonttools': ('Konverterar OpenType- och TrueType-typsnitt till och från XML – körbara filer', 'Corrected font format support.'), 'libcanberra-dev': ('Enkelt gränssnitt för uppspelning av händelseljud – utvecklingsfiler', 'Corrected headers and event sound wording.'), 'libghc-data-default-dev': ('Klass för typer med ett standardvärde', 'Checked default type class.')}
PINNED={'libalsaplayer0': ('2ce8f3f3e4e94eb87699de4cd822ad73d285d3c56a351712ae2fe777d323bd6f', '5dddc46d108ac1531598d7091db723083a0abc7905b8a48765233eb4ff5c78ae'), 'netsurf-gtk': ('ca45838b9513336a372f36df5e9de4cdd5a821daa3ee3e33b37e1f021f9d3cb6', '1e8aa5e7ef5f1a052561c1abb766ffb436ecb7d34d632e1b14c45c5d61fe4b98'), 'texworks': ('937f7a5ece81b96bb401e72e6516704968beeba2a724fe4f36f9681116ba4168', 'bc75e569d1c60fbc38d65851bdc6fe3270c7737c054cdfa628274a1fc7671b15'), 'camlp5': ('23234ddc9408f8736725556f7aa96ea532d89412743fc539609ea0f5744f44d2', '97f4f5b0a913241340b0aed915b6e113e457c461e99edc70c7042ab9b350f20d'), 'sdcc': ('29ceae8df9b0c2d4be0b754a1640ac0a51758c0fa165bfed9bf9101aa94997fb', 'cfad84eba66286cf87a25da395f5416755bd8c2eb71c7d6fb8eae481c3766225'), 'fonttools': ('787bb17792c6e7babaff782d954275e224db6f89962539e42f1dbbadd03dcf79', '3247543fa4d9f91c6638c60de2ae7c65669592b0e06f3c14b4a1d09dea52d3a8'), 'libcanberra-dev': ('d808750ae441c28a4cf4e79fc95e380545a98268923008ba5db0302b3e379fb1', 'ba424f8b5bbcd674d9e8a93f2d414bc871d529da5ef3b41046c79ab279d3aa23'), 'libghc-data-default-dev': ('725ac26355eac5d5c3d2e1ddc2bbf4e29d38ecbb314ea5a158199364a5eb004e', '7e5abc2f8dcf28f19adab04176558679de49af966ed042ccf31ac477eee22fcb')}
LONGS={'libalsaplayer0': ' Detta paket innehåller gränssnittsbiblioteket för alsaplayers\n insticksmoduler.', 'netsurf-gtk': ' NetSurf är en resurssnål webbläsare för flera plattformar. Den strävar\n efter att ge heltäckande återgivning av HTML 5 med CSS 2 med liten\n resursförbrukning utan att kompromissa med prestandan.\n .\n Denna version använder GTK+-verktygssatsen.', 'texworks': ' En miljö för att skriva TeX-dokument (LaTeX, ConTeXt med flera), med en\n Unicode-baserad, TeX-medveten redigerare, en integrerad PDF-visare och ett\n enkelt, tydligt gränssnitt för tillfälliga och icke-tekniska användare.\n .\n TeXworks är inspirerat av Dick Kochs prisbelönta TeXShop för Mac OS X,\n som har gjort högkvalitativ typsättning med TeX tillgänglig för en bredare\n grupp användare utan ett tekniskt eller avskräckande gränssnitt. Målet med\n TeXworks är att ge användare på andra plattformar, särskilt GNU/Linux och\n Windows, en liknande integrerad och lättanvänd miljö.', 'camlp5': ' Objective Caml (OCaml) är en implementation av språket ML som bygger på\n dialekten Caml Light, utökad med ett komplett klassbaserat objektsystem och\n ett kraftfullt modulsystem i stil med Standard ML.\n .\n CamlP4 är en förprocessor och formatterare för Objective Caml. Det erbjuder\n verktyg för syntax (strömparsrar och grammatiker) och möjlighet att ändra\n språkets konkreta syntax (citat och syntaxutökningar).\n .\n Detta paket innehåller den ”klassiska” versionen av de körbara CamlP4-filerna\n och biblioteken för förbehandling och formatering av OCaml-källkod både\n interaktivt och satsvis. Den ”klassiska” versionen är den implementation av\n CamlP4 som distribuerades med OCaml före version 3.10.', 'sdcc': ' SDCC är en C-kompilator för mikrokontroller i familjerna Intel MCS51,\n HC08, PIC, GameBoy Z80, DS80S390, Z80, Z180 och STM8.\n .\n Detta paket innehåller kompilatorn, assemblatorer och länkare.', 'fonttools': ' FontTools/TTX är ett bibliotek för att hantera typsnittsfiler från Python.\n Det stöder läsning och skrivning av TrueType/OpenType-typsnitt och AFM-filer\n samt läsning och delvis skrivning av PS Type 1-typsnitt. Det innehåller också\n ett verktyg som heter ”TTX” och konverterar TrueType/OpenType-typsnitt till\n och från ett XML-baserat format.\n .\n Detta paket tillhandahåller de körbara programmen i paketet fontTools.', 'libcanberra-dev': ' libcanberra definierar ett enkelt abstrakt gränssnitt för att spela upp\n händelseljud.\n .\n Detta paket innehåller headerfiler och bibliotek för att utveckla program\n som spelar upp händelseljud med libcanberra.', 'libghc-data-default-dev': ' Det tillhandahåller en klass för typer med ett standardvärde.\n .\n Detta paket tillhandahåller ett bibliotek för programmeringsspråket Haskell.\n Se http://www.haskell.org/ för mer information om Haskell.'}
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
  (ROOT/'DDTP-nonqt-review-289.json').write_text(json.dumps(evidence,ensure_ascii=False,indent=2)+'\n')
  print('Requeued',len(jobs),'exact revisions for separate local comparison')
 finally:db.close()
if __name__=='__main__':main()
