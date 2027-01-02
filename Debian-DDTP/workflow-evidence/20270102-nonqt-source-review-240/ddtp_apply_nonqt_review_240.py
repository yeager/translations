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

TEXT={'qterminal-l10n': ('Språkpaket för qterminal', 'Clarified localization files.'), 'libcamd3': ('Bibliotek för symmetrisk approximativ minimigradsordning av glesa matriser', 'Corrected approximate minimum degree ordering terminology.'), 'python3-parted': ('Python 3-gränssnitt för libparted', 'Clarified Python extension.'), 'yaru-theme-gtk': ('Yaru GTK-tema från Ubuntu-gemenskapen', 'Corrected community and discourse terminology.'), 'ruby-oj': ('Snabb JSON-parser och serialiserare för Ruby', 'Corrected JSON data interchange grammar.'), 'libpoppler-dev': ('Utvecklingsfiler för PDF-renderingsbiblioteket', 'Clarified development libraries.'), 'r-cran-tidyselect': ('Välj från en uppsättning strängar', 'Corrected backend and selection terminology.'), 'anthy-common': ('Japansk kana-kanji-konvertering – ordbok', 'Restored exact configuration path and dictionary file grammar.')}
PINNED={'qterminal-l10n': ('4648a6f8f5ed17d427e5ce31fee81b19443154c567ba01fa0f012f8e1361e09b', 'cd3ea994151c3df5096b1784e377181349bcc703732c8c6b621279f329fab811'), 'libcamd3': ('93b302e144c286c859544c980613d8b74efd0dcef82298d83b669ca8ff21ada4', '4fa11985ee50c303600fb8a601c4864efcfc0087fdb9ac5d974626239b6b9433'), 'python3-parted': ('90c3d772288164fee1003261289654145df2c9fade5c57f227e8c3d0e32b94c8', '6d360eaa3acb4b07bb65216e7c144250a82a2534e439b6f4bda8411262174f29'), 'yaru-theme-gtk': ('74df06eb56d0eda00aa11054a5f344a2720913d17d607f236b4e16f0b7120440', '1d86cf1c68f2169f90afcabc458cb4a4df63e4e81c4622feeb76603bb89b345f'), 'ruby-oj': ('d9b413dfe163e3dac5c169f05f7f55c7a31405af12b0729dd730cfcef71964f7', '2c26bc30d55e8fdaaaf226bcf5a7959314d5fb7f4767fa7df87e14d50e5d8553'), 'libpoppler-dev': ('e9b907da4b36862b06eda5a0e264450d2593c057fe27be02481471376735a326', '8be3ba85dd1f49a415526c366daeadfa0c231c20e4066eac1bc3b78fc25242a5'), 'r-cran-tidyselect': ('8969f2fd1f25508ef241941578a954f1c7c723efaa6a83a0102ee44e28ef2cb3', '030a52d377796c58ce1787cd3d3650a9526d5286f8fcac0d19eed20daa428856'), 'anthy-common': ('12c62429d6817dedb38835e4199cb28023dced1ed839b7b677a4a289f1f8af2a', '382d61028b81c9146d358ec5ee7f25c5c7e4c6007153127743f95db8c0652406')}
LONGS={'qterminal-l10n': ' L10n-filerna för qterminal.\n .\n Detta paket innehåller de lokaliseringsfiler som behövs för qterminal.', 'libcamd3': ' Suitesparse är en samling bibliotek för beräkningar med glesa matriser.\n .\n CAMD-biblioteket tillhandahåller en uppsättning rutiner för försortering av\n glesa matriser före Cholesky eller LU factorization, med hjälp av algoritmen för approximativ minimigradsordning med valfria\n ordningsbegränsningar.', 'python3-parted': ' pyparted är en uppsättning Python-moduler som ger Python-programmerare ett\n gränssnitt till libparted (http://www.gnu.org/software/parted), GNU\n parted-biblioteket för diskpartitionering och hantering av filsystem.\n .\n Detta paket innehåller själva Python 3-tillägget.', 'yaru-theme-gtk': ' Detta är temat, bättre än en burrito, som formas av gemenskapen på Ubuntu Discourse.\n .\n Paketet innehåller delarna av temat för GTK 3 och GTK 4.\n .\n Mer information om utvecklingen finns här:\n https://community.ubuntu.com/c/desktop/theme-refresh.', 'ruby-oj': ' JSON (eller JavaScript Object Notation) är en textbaserad öppen standard\n utformad för läsbart datautbyte mellan människor.\n .\n Oj (Optimized JSON) är ett Ruby-bibliotek som har skapats för att ge snabbare\n hantering av JSON, för att analysera JSON och serialisera objekt.', 'libpoppler-dev': ' Poppler är ett bibliotek för PDF-rendering baserat på PDF-läsaren Xpdf.\n .\n Detta paket innehåller de utvecklingsbibliotek som behövs för att bygga\n program med Poppler.', 'r-cran-tidyselect': ' En bakgrundskomponent för urvalsfunktionerna i tidyverse. Gör det enkelt att implementera\n select-liknande funktioner i egna paket på ett sätt som är konsekvent med\n andra gränssnitt för urval i tidyverse.', 'anthy-common': ' Anthy är en kana-kanji-konverteringsmotor för japanska. Den konverterar hiragana\n text till blandad kana och kanji. Det är implementerat som ett bibliotek och lagrar\n privat information i ~/.anthy/.\n .\n Detta paket tillhandahåller gemensamma ordlistedatafiler.'}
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
  (ROOT/'DDTP-nonqt-review-240.json').write_text(json.dumps(evidence,ensure_ascii=False,indent=2)+'\n')
  print('Requeued',len(jobs),'exact revisions for separate local comparison')
 finally:db.close()
if __name__=='__main__':main()
