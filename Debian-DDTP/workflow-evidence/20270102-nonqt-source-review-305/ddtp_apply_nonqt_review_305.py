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

TEXT={'cloud-image-utils': ('verktyg för hantering av molnbilder', 'Clarify running cloud images and querying their data.'), 'libpri1.4': ('Bibliotek med specifikationer för primärhastighets-ISDN', 'Use consistent ISDN terminology and complete the final sentence.'), 'libosinfo-bin': ('Verktyg för att fråga osinfo-databasen via libosinfo', 'Clarify library API and database query terminology.'), 'xen-utils-common': ('Xen-administrationsverktyg – gemensamma filer', 'Use Swedish terms for user-space tools and host and guest domains.'), 'libwhereami0': ('Hitta den aktuella körbara filen och modulen', 'Clarify the two-file drop-in library description.'), 'digikam-private-libs': ('Privata bibliotek för digiKam-insticksprogram', 'Correct grammar and library path terminology.'), 'libbackuppc-xs-perl': ('Perl-modul med C-bakände för BackupPC 4', 'Use Swedish compound spelling for Perl module and C backend.'), 'radeontop': ('Verktyg för att visa belastningen på Radeon-GPU:er', 'Clarify GPU utilization and graphics component terminology.')}
PINNED={'cloud-image-utils': ('d0d8c85852b66bbb6cbfde019f5641ac29e844f0780208a7b66762a9bca6251b', '0a34fefd2094f3e87836662c5d4e128a1e958e8be9396b8b4f8a2f505ace4cc2'), 'libpri1.4': ('fe13f5a9421b11f721fe28c8ec50a5b058296c2cecae437e614d3dd8aad4a904', 'c50f28e3ef1cbf51ff49a7d30b80158d0f8b22db3856a9d110e0a36c5ac61d54'), 'libosinfo-bin': ('781fe8fb165e9dd419a4550f977a721ea3c5d42d5ea0430bebe8e3c1abc7b2ef', '538747899f37df0639322c4f05166ca2f5d5633d46021ddf227bde7f2c684e24'), 'xen-utils-common': ('53b17c4522baa46e7e563c78d4b8f3e1bf6df00ba43afd8f2242834807b21075', '46afcb7cea810c50805aca5c00b6258ad85cbff77495eec7f4523d090e0c1554'), 'libwhereami0': ('814096e310adfb762986a1d611fb2a7268a570c1e8c759fa815420602613f4eb', 'c7a4e3e52fb2169fc67149c0c5b31885f66835609600b4b00fb1c847a344bf84'), 'digikam-private-libs': ('a3415910dd16177ecc23036c93a35cba171e71aca14972f68f3d68f1deed9889', '52751b42cf79f5b645edf963e7e6a3b397e689316bfae21f12b66ef2ff4572e4'), 'libbackuppc-xs-perl': ('408ad394407a95d209a19f60b476c3b70d11b284995be9d9533ec1d5db09925a', 'bbd3fad00469597f2fa61553255bf35ab7d3bed4b535817c552991c5242e3fc2'), 'radeontop': ('050f6717fa51461e716d3e5cae207845550df9fb61f07b9993f0012d74f67305', '87ec6759afe719f8305540870f90207a6ed061e1bd4ed9a182f1088416b32e15')}
LONGS={'cloud-image-utils': ' Detta paket innehåller en rad användbara verktyg för att arbeta med\n molnbilder. Det innehåller verktyg som hjälper dig att modifiera och köra molnbilder samt söka efter data som hör till dem.', 'libpri1.4': ' En C-implementation av specifikationen för primärhastighets-ISDN. Den baserades\n på Bellcore-specifikationen SR-NWT-002343 för nationell ISDN. Den 12 maj 2001\n hade den testats med protokollen NI-2, Nortel DMS-100 och Lucent 5E Custom på\n växlar från Nortel och Lucent.', 'libosinfo-bin': ' libosinfo är ett GObject-baserat biblioteks-API för att hantera information om\n operativsystem, hypervisorer och de (virtuella) hårdvaruenheter de kan stödja.\n Det innehåller en databas som innehåller enhetsmetadata och tillhandahåller\n API:er för att matcha och identifiera lämpliga enheter för att distribuera ett\n operativsystem på en hypervisor.\n .\n Paketet innehåller körningsfilerna för att upptäcka operativsystem och söka i\n databasen.', 'xen-utils-common': ' Verktyg i användarutrymmet för att hantera ett system som virtualiserats genom Xens virtuella maskinövervakare.\n .\n Detta paket krävs endast på värdsystemet (domän 0) och inte på de virtuella\n gästsystemen (domän U).', 'libwhereami0': ' Ett fristående bibliotek med två filer som kan läggas till direkt för att lokalisera den aktuella körbara\n filen och den aktuella modulen i filsystemet. Stöder många plattformar,\n inklusive Windows, Linux och macOS.', 'digikam-private-libs': ' Det här paketet innehåller privata bibliotek som ska användas av digikam.\n .\n Biblioteken är endast avsedda för digiKam eftersom de installeras i en\n privat bibliotekskatalog.', 'libbackuppc-xs-perl': ' BackupPC::XS implementerar olika BackupPC-funktioner i en modul som kan\n anropas från Perl.\n .\n Denna modul krävs för BackupPC version 4 och senare.', 'radeontop': ' radeontop är ett litet verktyg som gör det möjligt att övervaka användningen\n av Radeon-grafikprocessorer från R600-serien och nyare med hjälp av\n odokumenterade prestandamätare i hårdvaran. Verktyget fungerar med de\n fria drivrutinerna.\n .\n Den visar utnyttjandet av grafikpipelinens, händelsemotorn, hörncache,\n hörngrupper och tessellator, texturadressering och cache, skuggningsenheterna och\n mer, både med ett relativt procentvärde och ett färgglatt stapeldiagram.'}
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
  (ROOT/'DDTP-nonqt-review-305.json').write_text(json.dumps(evidence,ensure_ascii=False,indent=2)+'\n')
  print('Requeued',len(jobs),'exact revisions for separate local comparison')
 finally:db.close()
if __name__=='__main__':main()
