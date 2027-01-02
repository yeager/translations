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

TEXT={'python3-wurlitzer': ('Fånga utdata på C-nivå i kontexthanterare', 'Clarified stdout redirection and context manager terminology.'), 'jsvc': ('Omslagsprogram för att starta Java-program som demoner', 'Corrected native executable and Java daemon wording.'), 'python3-enchant': ('Stavningskontrollbibliotek för Python 3', 'Clarified Python bindings and wrapper classes.'), 'ruby-augeas': ('Augeas-bindningar för Ruby', 'Clarified configuration tree conversion.'), 'dosbox': ('x86-emulator med Tandy/Herc/CGA/EGA/VGA/SVGA-grafik, ljud och DOS', 'Corrected emulator platform and sound device wording.'), 'libzephyr4': ('Projekt Athenas aviseringstjänst – bibliotek utan Kerberos', 'Corrected notification and windowgram terminology.'), 'r-cran-abind': ('GNU R-funktionen abind för att sammanfoga flerdimensionella arrayer', 'Clarified array dimensions and generalization.'), 'r-cran-readxl': ('GNU R-paket för att läsa Excel-filer', 'Preserved file extensions and library URLs.')}
PINNED={'python3-wurlitzer': ('55be0cc7da224d8122afdde170dd6cb75aa08287f8c90deacbeec82d5db12400', '0111efc4bd2fed56c4bc41ed347d09765316d01a226188f1870b56f013b5b85e'), 'jsvc': ('0ac25297e8f5de5ce0d865d272b45f03d068159513ce0feb3629a8c147ed7b02', '76f7f92ce8a645cbbb285cc5f25e0cef9a5acf580ed24f9800d32cddbedd9f4b'), 'python3-enchant': ('0c3aec11c24151065d925122eef1f8e144c00ce8e033d91f3ba62186b56e65a0', '62128cb3cb7fbfdab9985cfe2d2de6316d5edc0be95d567fc7bac5e73eacf501'), 'ruby-augeas': ('c7207f6e7b144c7541b33202dcc4c8e2b688e31a6cbd52c870cf98346d609054', 'fb0043e66145532cc345bbf745338aee12c7ef342afb7280b3dc49b2ca7784ac'), 'dosbox': ('b3852df782d7530587f3f1660e8f631c3ed084cdc70db626a05915afea6671bf', 'ae4aba81182666b5c5015336527b2ae5e51ca4001bbd248e604991ea95d44b85'), 'libzephyr4': ('213373fdf301f782fd712225d1527adece2c691687213307a9de1b01e62c3fa2', 'a884e7228c53a10e02fec6cf3067b484d1eb8da757360f92b752779b42fc6065'), 'r-cran-abind': ('a39c26225626128acbea9b2535f8fb37efeb4de2be5e3d51b0f5eb9369cdb8ac', '5ca2a7f965f708704a35d71db732d8df94f1b6714e76e367ae20915fb0d24a51'), 'r-cran-readxl': ('8af0faa98ce5bbe637276cce7d89ad0cb669e2741786ff71e1d1afd204a4cdd6', '43583b56da09a948e63d1338045e55dfa87f28ca9eca79ab6928af08d4ac9646')}
LONGS={'python3-wurlitzer': ' En vanlig uppgift i Python, särskilt vid testning eller felsökning, är\n att omdirigera sys.stdout till en ström eller fil medan kod körs. Att bara\n omdirigera stdout är dock inte alltid så enkelt som man kan tro. Det blir\n särskilt intressant när du också vill omdirigera stdout från C-kod som körs\n i Python-processen, inklusive Python-moduler implementerade som C-tillägg.\n Det är knepigt och leder in i filbeskrivarnas, buffertarnas och\n systemanropens värld.\n .\n Detta paket stöder omdirigering av dessa utdata på ett enkelt sätt med\n hjälp av en kontexthanterare.', 'jsvc': ' Detta är det inbyggda programmet för att starta Java-program som\n demoner när de implementerar vissa gränssnitt från paketet\n libcommons-daemon-java.', 'python3-enchant': ' PyEnchant består av Python-bindningar till stavningskontrollbiblioteket\n Enchant och några omslagsklasser. Det omfattar all funktionalitet i\n Enchant i ett pythonanpassat objektorienterat gränssnitt och erbjuder\n även funktioner på högre nivå som saknas i C-API:et.', 'ruby-augeas': ' Augeas är ett verktyg för att redigera konfigurationer. Det tolkar\n konfigurationsfiler i deras ursprungliga format och omvandlar dem till\n ett träd. Konfigurationen ändras genom att trädet fylls i och sedan\n sparas tillbaka till konfigurationsfilerna i deras ursprungliga format.', 'dosbox': ' DOSBox är en x86-emulator med Tandy/Hercules/CGA/EGA/VGA/SVGA-grafik,\n ljud och DOS. Den är utformad för att köra gamla DOS-spel på plattformar\n som saknar stöd för DOS.\n .\n Följande äldre ljudenheter emuleras: PC Speaker, Creative CMS/Gameblaster,\n Tandy 3 voice, Adlib, Sound Blaster Pro/16, Disney Soundsource och Gravis\n Ultrasound. MPU-401 vidarebefordras till värden.', 'libzephyr4': ' Zephyr härstammar från Project Athenas ursprungliga system ”Instant\n Message” och låter användare skicka meddelanden till andra användare\n eller grupper. Inkommande Zephyr-meddelanden kan visas som windowgrams\n (tillfälliga X-fönster) eller som text i en terminal.\n .\n Paketet tillhandahåller biblioteken utan stöd för Kerberos.', 'r-cran-abind': ' Detta paket tillhandahåller funktionen abind, en generalisering av\n funktionerna cbind och rbind i R:s baspaket. Funktionen abind tar en\n sekvens av vektorer, matriser eller arrayer och skapar en enda array med\n samma eller högre dimension.', 'r-cran-readxl': ' Paketet readxl importerar Excel-filer till R. Det stöder .xls via det\n inbäddade C-biblioteket libxls (http://sourceforge.net/projects/libxls/)\n och .xlsx via det inbäddade C++-biblioteket RapidXML\n (http://rapidxml.sourceforge.net).'}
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
  (ROOT/'DDTP-nonqt-review-213.json').write_text(json.dumps(evidence,ensure_ascii=False,indent=2)+'\n')
  print('Requeued',len(jobs),'exact revisions for separate local comparison')
 finally:db.close()
if __name__=='__main__':main()
