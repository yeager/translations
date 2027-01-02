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

TEXT={'r-cran-reformulas': ('GNU R-paket för formler med slumpmässiga effekter', 'Corrected random-effects formula terminology.'), 'wspanish': ('Spanska ordboksord för /usr/share/dict', 'Clarified incomplete Spanish word list.'), 'libgranite-common': ('Utökning av GTK+ (gemensamma filer)', 'Preserved elementary OS product name.'), 'libgranite6': ('Utökning av GTK+-biblioteken', 'Clarified GTK+ widgets and shared library.'), 'libhdf5-dev': ('HDF5 – utvecklingsfiler – seriell version', 'Corrected serial build and parallel I/O wording.'), 'libudunits2-0': ('Bibliotek för hantering av enheter för fysikaliska storheter', 'Clarified physical units and conversion operations.'), 'xfce4-diskperf-plugin': ('Insticksprogram för visning av diskprestanda i Xfce4-panelen', 'Corrected disk performance statistics terminology.'), 'crudini': ('Verktyg för att hantera ini-filer', 'Clarified CRUD functionality and ini variants.')}
PINNED={'r-cran-reformulas': ('9a0ea92fb48a6851d6bf49a1beb8862fff66e82e857f07bb98ca942491b012ff', '8d7b37929f632a9bfe1f2472d07d4c05a9399d5e364fc6b34d8fc54cc32077f3'), 'wspanish': ('df647ba71ba6443d165b8dd1679938b9baa0625a7511c8d7e914aa3220965c15', 'be925bbd64613e91fe2e0297ad0cb59228a6cf78c51917620e43ac679f9d1140'), 'libgranite-common': ('88026360abebb6741f857b772025639adf76a5ab1417f12d22af65dfeecf5ecc', 'e49b024a797cccc230b44e59b60755ce6433f36e353490ee41c936ab50ca2e4a'), 'libgranite6': ('f206b1bcd2722b2d8e29c7de5f4d63bf08f8266c718a2eed0dbb52b2db720ed3', 'da4ac81decc0fbbd865428f6515726b22bb983ac0834857ec761d6ebdc3a98e1'), 'libhdf5-dev': ('200b5df43fec2fda2d9d1eafec4361157fad2960a4130f8eebdbfa5b7a6bb996', '02a3354dd6e87e0f49718bee3ec4aed09c03f34656a3ecaa656631c4e55115d4'), 'libudunits2-0': ('76ea5963074c1717160d0646cdd86c0f8a6a23311e384355e842f5909c43f3d9', 'd065303a2d5474484f2afbff8c2a8627baa0146e629c32daacabdbb1cea3ed5c'), 'xfce4-diskperf-plugin': ('cda1054c29f289dcb7d89a007d4041abffc2a89be884a97c69e807ed43fe2839', '543fc6c79248469746ddce87f63bd5b7e5dddb8ca6879ead684466e1d09df865'), 'crudini': ('37200c18f271c243015dae1bf7f4207b2cce86df25229e5b5ae7d95c8fdec7e9', '73fa00a03c7af8503965956c83f457c278d0e13eb48e5e9c39b33f281bb35c28')}
LONGS={'r-cran-reformulas': ' Tar emot och bearbetar formler som innehåller komponenter för\n slumpmässiga effekter, formaterade som i lme4, glmmTMB med flera.\n Paketet innehåller olika hjälpfunktioner.', 'wspanish': ' Detta paket innehåller en alfabetisk lista över några spanska ord.\n .\n Ordlistan är inte avsedd att vara fullständig, och många ord har inte\n utvecklats till alla former.', 'libgranite-common': ' Granite är en utökning av GTK+. Det tillhandahåller bland annat\n komplexa widgetar och bekvämlighetsfunktioner för program byggda för\n elementary OS.\n .\n Detta paket innehåller gemensamma filer som biblioteket behöver.', 'libgranite6': ' Granite är en utökning av GTK+. Det tillhandahåller bland annat\n komplexa widgetar och bekvämlighetsfunktioner för program byggda för\n elementary OS.\n .\n Detta paket innehåller det delade biblioteket.', 'libhdf5-dev': ' Hierarchical Data Format 5 (HDF5) är ett filformat och bibliotek för\n lagring av vetenskapliga data. HDF5 utformades och implementerades för\n att åtgärda bristerna i HDF4.x. Det har en kraftfullare och flexiblare\n datamodell, stöder filer större än 2 GB och har stöd för parallell I/O.\n .\n Detta paket innehåller utvecklingsfiler för seriella plattformar.', 'libudunits2-0': ' Paketet UDUNITS stöder enheter för fysikaliska storheter, till exempel\n meter och sekunder. Det stöder omvandling mellan sträng- och\n binärrepresentationer av enheter, aritmetiska operationer på enheter\n och omvandling av numeriska värden mellan kompatibla enheter. Paketet\n är skrivet i C.', 'xfce4-diskperf-plugin': ' DiskPerf är ett insticksprogram för panelen i skrivbordsmiljön Xfce.\n Det visar prestandastatistik för diskar och partitioner baserat på\n rsect/wsect-data från Linux-kärnan.', 'crudini': ' crudini är ett verktyg som förenklar läsning och uppdatering av\n ini-filer från skalskript. Namnet kommer av att det har\n CRUD-funktionalitet. Det kan hantera de flesta varianter av ini.'}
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
  (ROOT/'DDTP-nonqt-review-233.json').write_text(json.dumps(evidence,ensure_ascii=False,indent=2)+'\n')
  print('Requeued',len(jobs),'exact revisions for separate local comparison')
 finally:db.close()
if __name__=='__main__':main()
