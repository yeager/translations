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

TEXT={'r-cran-utf8': ('Unicode-textbearbetning', 'Clarified Unicode processing tasks.'), 'cd-discid': ('Verktyg för CDDB DiscID', 'Corrected disc ID output and backend terminology.'), 'gperf': ('Generator för perfekta hashfunktioner', 'Clarified perfect hash lookup.'), 'img2pdf': ('Förlustfri konvertering av rasterbilder till PDF', 'Corrected lossless image embedding and size comparison.'), 'drawing': ('Enkelt ritprogram för GNOME-skrivbordet', 'Clarified drawing features.'), 'librsvg2-dev': ('SAX-baserat renderingsbibliotek för SVG-filer – utveckling', 'Corrected development files and SVG terminology.'), 'node-color-convert': ('Funktioner för färgkonvertering', 'Corrected color formats and Node.js description.'), 'r-cran-conquer': ('GNU R-paket för konvolutionsbaserad utjämnad kvantilregression', 'Corrected quantile regression terminology.')}
PINNED={'r-cran-utf8': ('82e590b5515fd906b1fb4e18c280db087b87bc6c0cbfd427a33429457a6a987a', 'b5e71b35016cb04a6f9d493e918ceabd225d6ca8953d3ae1538e1f385b0c0415'), 'cd-discid': ('7454e64ea9c50b1df001310dc25393b0f71dbef20ea92a93637f01bbb0fbad4f', 'd69094352606a0dab69eaf837f0af2a96e438716008aa2074debe60cdb243619'), 'gperf': ('9b4dd516aa74f7f44882142f29ccfb2cd36de05aa7c34e5b6ab785edcdf6aafb', '7397a17929a3f8f9ece5bf3ea23a50e24e83f7fc3414afe37db8569cf690091c'), 'img2pdf': ('8d5832dc3ef6958c87b2ce6480ec4c505e73fdb2bbc7bac939e4fc13c6e491da', 'dfee3e5bfba1de8d2a8ed099525281202be316f4480cd847b2d249f0a0a21921'), 'drawing': ('3a5ae37a045aa1af1e8a0e5db5afcd1eae6ce7f7ecab454e1150c917d8a790df', '489437f23d00742a5e10b72726a2e73ae56156cff5428f5827a17323fc3a0c20'), 'librsvg2-dev': ('b3ce0a773e9da6934392b476014bf68f5dbe8ebee7360135c39c03a2d4508ac5', 'f0f0bc6ae6aa7e0ce7e424783977edccd2628513e96fef5421530bcf38ad02ac'), 'node-color-convert': ('240d6df2ab79131c075b0adf62ffe82cb47177c537884992f0a80a01982b24c1', '4d9e34eb1caed68f445cc34f4ed9c3d6e50ca9ba0811c2dc895e0772cd6f113f'), 'r-cran-conquer': ('ab531a80aaacf988ad0e645b42209d96816e96a1a1a4c913fdc7b9d0cc764f45', '1160a61cdd4cb11f66f0bad3ac2c1fa572c40109ab13d4f3f1fb7f9d33aeb919')}
LONGS={'r-cran-utf8': ' Bearbeta och skriv ut internationell text kodad i UTF-8 (Unicode). Mata in,\n validera, normalisera, koda, formatera och visa.', 'cd-discid': ' För att kunna göra CDDB-sökningar över Internet måste du känna till DiscID för\n den CD du söker efter. cd-discid ger dig den informationen. Det skriver ut DiscID,\n antalet spår, ramförskjutningen för alla spår och CD-skivans totala längd i\n sekunder på en rad i ett format avgränsat med mellanslag. cd-discid utformades\n som ett bakändesverktyg för cdgrab (nu abcde) men fungerar oberoende av det.', 'gperf': ' gperf är ett program som genererar perfekta hashfunktioner för uppsättningar\n av nyckelord.\n .\n En perfekt hashfunktion är helt enkelt: En hashfunktion och en datastruktur\n som möjliggör igenkänning av ett nyckelord i en uppsättning ord med hjälp av\n exakt 1 åtkomst till datastrukturen.', 'img2pdf': ' Programmet tar en lista med rasterbilder och skapar en PDF-fil med\n bilderna inbäddade. JPEG- och JPEG2000-bilder inkluderas utan omkomprimering.\n Rasterbilder i andra format inkluderas med zip/flate-kodning, vilket\n vanligtvis ökar den resulterande filstorleken. Format som PNG komprimeras\n bättre än PDF, som bara zip/flate-komprimerar RGB-data. Verktyget kan därför\n bädda in bilder förlustfritt i en PDF-fil med ett förhållande mellan kvalitet\n och filstorlek som vanligen är bättre för JPEG och JPEG2000, eller lika bra\n för andra format, jämfört med befintliga verktyg.\n .\n Detta paket innehåller det körbara programmet.', 'drawing': ' Drawing är ett enkelt bildredigeringsprogram som liknar MS Paint och är\n utformat för GNOME-skrivbordsmiljön. Det innehåller en uppsättning\n bildbehandlingsverktyg för dagliga grundläggande bildredigeringsbehov.', 'librsvg2-dev': ' Rsvg-biblioteket är en effektiv renderare för Scalable Vector Graphics (SVG)-bilder.\n .\n Detta paket tillhandahåller de nödvändiga utvecklingsbiblioteken och\n headerfilerna som behövs för utveckling med librsvg.', 'node-color-convert': ' Color-convert är ett bibliotek för färgkonvertering i JavaScript och Node.js.\n Det konverterar i alla riktningar mellan rgb, hsl, hsv, hwb, cmyk, ansi,\n ansi16, hex-strängar och CSS-nyckelord, med avrundning till närmaste värde.\n .\n Node.js är en händelsebaserad JavaScript-motor för serversidan.', 'r-cran-conquer': ' Paketet erbjuder snabb och exakt konvolutionsbaserad utjämnad\n kvantilregression. Det använder Barzilai–Borwein-gradientnedstigning med\n Huber-regression som startvärde. Konfidensintervall för\n regressionskoefficienter beräknas med multiplikatorbootstrap.'}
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
  (ROOT/'DDTP-nonqt-review-248.json').write_text(json.dumps(evidence,ensure_ascii=False,indent=2)+'\n')
  print('Requeued',len(jobs),'exact revisions for separate local comparison')
 finally:db.close()
if __name__=='__main__':main()
