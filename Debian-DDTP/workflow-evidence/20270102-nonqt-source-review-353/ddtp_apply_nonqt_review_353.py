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

TEXT={'kdump-tools': ('Skript och verktyg för att automatisera kdump (kraschdumpar i Linux)', 'Compared full signed source and corrected Swedish terminology and grammar.'), 'python3-nh3': ('Python-bindningar till HTML-sanering med ammonia (Python 3)', 'Compared full signed source and corrected Swedish terminology and grammar.'), 'pcre2-utils': ('Nytt Perl-kompatibelt bibliotek för reguljära uttryck – verktyg', 'Compared full signed source and corrected Swedish terminology and grammar.'), 'ksmtuned': ('Aktiverar och anpassar Kernel Samepage Merging', 'Compared full signed source and corrected Swedish terminology and grammar.'), 'universal-ctags': ('Bygger taggfilindex över definitioner i källkod', 'Compared full signed source and corrected Swedish terminology and grammar.'), 'libmcpp0': ('Alternativ C/C++-preprocessor (delat bibliotek)', 'Compared full signed source and corrected Swedish terminology and grammar.'), 'r-cran-sparsem': ('GNU R-paket för grundläggande linjär algebra med glesa matriser', 'Compared full signed source and corrected Swedish terminology and grammar.'), 'uim-gtk3-immodule': ('Universell inmatningsmetod – IM-modul för GTK+ 3', 'Compared full signed source and corrected Swedish terminology and grammar.'), 'libjxl-dev': ('JPEG XL-bildkodningssystemet ”JXL” (utvecklingsfiler)', 'Compared full signed source and corrected Swedish terminology and grammar.')}
PINNED={'kdump-tools': ('524ab15970d62b0bb28bcb00e5c8c3d3d2f6ad19063e2007fa20b3cdc65d2c6a', '3c9e9c467742108bda07a8a6326e4167e019127357cb414b3bef781946643dfc'), 'python3-nh3': ('0ce43d1e8747dbe8f205b1f470989ab0e43534ff368432f0a05309a1e4ddb343', 'f35cbd5091fd9ad2c0faf2f31d39ba87eb7834be3f145ec28ac1f822600ca89b'), 'pcre2-utils': ('baacf7e1202a4a951eb59b03300a1d631cb2ea38ba29ac20221e9581681e5d04', '43416dbee86d86d239eab424e90ee2d3d1099503f4c129ff3390acd20fbda76c'), 'ksmtuned': ('58ccdc186f46179e06be182d18250c3706f53403148d9945d968ab5fbca01f04', '40c1ded5a0ccb1b4954ffac48f9815c9351e570aea746ee1c61e9842e754b8ae'), 'universal-ctags': ('a40e126f44daaacfe5f892c2e16c4ad329e75bb146d86841d18ff1ac823c979d', '05a3165eb8a5257a46dc8dea59e5bac37916cba8f356209d2079747a98311bff'), 'libmcpp0': ('e132ba85e8064731d8e15d413ebb3910114e56829fda0464e769c56a3cff4715', 'fd820b0798fcb5b4730747dd1eb45f36d60a2798e98efe2643af00a82b432c91'), 'r-cran-sparsem': ('e9a6942cc43a236e218417e6bc54387b93cf22d52373178392e8b07cb1b1a0f2', 'a264daa2c489c9986f0a861fbf8d8e96ada41c86355b716935705b172a17bf6b'), 'uim-gtk3-immodule': ('1329c61cfdc1d44e6050b56b874499ec683582adf31b27ece0098c6802ade987', 'a5eff0e8ac854572b08de8ed009ccd98d1859e464c9d2714da9b44ad4b3c63de'), 'libjxl-dev': ('d5faa2c18761e17585860491553f95085badaa727adef140d80abe559d254263', '6a658c83542a61ee2a3a5277f77d6f10f153e6fdf622abcd67425befbbfdc853')}
LONGS={'kdump-tools': ' kdump-tools innehåller ett init-skript och ett konfigurationsskript för att\n automatisera användningen av kdump. Det använder verktyget makedumpfile för\n att minska storleken på filen /proc/vmcore enligt användarens inställningar.\n .\n Läs /usr/share/doc/kdump-tools/README.Debian efter installationen för\n information om hur kdump aktiveras och konfigureras.', 'python3-nh3': ' nh3 tillhandahåller Python-bindningar till det Rust-baserade biblioteket\n ammonia för vitlistebaserad HTML-sanering\n (https://github.com/rust-ammonia/ammonia).\n .\n Detta paket innehåller Python 3-versionen.', 'pcre2-utils': ' Detta är PCRE2, den nya implementationen av PCRE, ett funktionsbibliotek för\n reguljära uttryck med syntax och semantik som ligger så nära språket Perl 5\n som möjligt. Nya projekt bör använda detta bibliotek framför det äldre\n biblioteket, som förvirrande nog kallas pcre3 i Debian.\n .\n Detta paket innehåller verktygen pcre2grep (som grep med PCRE) och pcre2test\n (ett testprogram för biblioteket som också är användbart för att experimentera\n med reguljära uttryck). Båda programmen är också användbara exempel på\n programmering med libpcre2.', 'ksmtuned': ' Paketet innehåller tjänsterna ksm och ksmtuned för att styra Kernel Samepage\n Merging. KSM är en funktion som sparar minne genom att slå samman anonyma\n (privata) sidor, men inte sidor i sidcachen.\n .\n Tjänsten ksm kan bara starta och stoppa KSM-tråden i kärnan. ksmtuned styr och\n anpassar KSM efter hur mycket minne de körande instanserna av qemu KVM\n använder.', 'universal-ctags': ' ctags analyserar källkod och skapar ett slags index som kopplar namn på\n viktiga element, till exempel funktioner, klasser och variabler, till de\n platser där de definieras. Indexet används av textredigerare som vi och Emacs\n för att gå till definitionen av ett angivet element.\n .\n Universal Ctags är en förgrening av Exuberant Ctags med fler funktioner och\n stöd för fler språk.', 'libmcpp0': ' Detta paket installerar den delade biblioteksversionen av mcpp.', 'r-cran-sparsem': ' Paketet SparseM implementerar grundläggande linjär algebra för glesa matriser.', 'uim-gtk3-immodule': ' Uim är ett bibliotek med moduler för inmatningsmetoder som stöder flera\n skriftsystem och kan fungera som gränssnitt till bland annat Anthy, Canna,\n PRIME och SKK för japanska, Pinyin för kinesiska, Byeoru för koreanska och\n M17n för många andra språk. De flesta funktionerna är implementerade i Scheme,\n vilket gör det enkelt och flexibelt.\n .\n Detta paket innehåller en IM-modul som ger stöd för uim i GTK+ 3.0-program.', 'libjxl-dev': ' JPEG XL-bildkodningssystemet (ISO/IEC 18181) är ett format för\n bildkomprimering med och utan förlust. Det har många funktioner och är\n särskilt optimerat för responsiva webbmiljöer så att innehållet återges väl på\n många olika enheter. Det innehåller också funktioner som underlättar\n övergången från det äldre JPEG-formatet.\n .\n Detta paket installerar utvecklingsfiler.'}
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
  (ROOT/'DDTP-nonqt-review-353.json').write_text(json.dumps(evidence,ensure_ascii=False,indent=2)+'\n')
  print('Requeued',len(jobs),'exact revisions for separate local comparison')
 finally:db.close()
if __name__=='__main__':main()
