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

TEXT={'libibverbs-dev': ('Utvecklingsfiler för biblioteket libibverbs', 'Use header terminology for development files.'), 'libumfpack6': ('Bibliotek för gles LU-faktorisering', 'Translate sparse LU factorization consistently.'), 'gnustep-multiarch': ('GNUstep Multi-Arch-stöd', 'Correct architecture-independent directory meaning.'), 'merkuro': ('Programpaket för e-post, kalendrar, kontakter och uppgifter', 'Correct application suite grammar and account terminology.'), 'gnome-shell-extension-dash-to-panel': ('Kombinerar GNOME Dash och huvudpanelen till en enda panel', 'Retain GNOME Dash and panel product terminology.'), 'antimicro': ('GUI för mappning till en spelkontroll', 'Use consistent Swedish gamepad terminology.'), 'libgit2-glib-1.0-0': ('glib-omslagsbibliotek för git-biblioteket libgit2', 'Use Swedish wrapper library terminology.'), 'python3-pycountry': ('ISO-databaser tillgängliga från Python 3', 'Clarify ISO definitions and translations.')}
PINNED={'libibverbs-dev': ('64c7a833664828dda0b4d9a13cd19548f87a9c542e71a90830a52c196f9ccd0f', '5305c0c6f5844aa3a705210450aa9ca905db907769f55c663bb27a39ea80e405'), 'libumfpack6': ('2463b6243f597ed6021955e83b0dd21d8174e4a3ba1226080aa4c68decbe943e', 'eb393391134ceab16f575541f5371dc87aaf2516b856ed82d62f4f9e3c4dd080'), 'gnustep-multiarch': ('450a1ad4d931c553415074a49121cfc74434bf358fa9cce92ae66c21d09b16bb', 'c625feca710fc26e92432bcdde699b044a596b0a8615f322a525877510677a53'), 'merkuro': ('a10e3b360acb143c11b6887e19948be52b09c538285c7bbdc75eaed06b7ab6bf', '2bd791a150e883b9b63387e1bd8f53c1142df7b7aa09d24766d984646a3493cc'), 'gnome-shell-extension-dash-to-panel': ('fb159f16766f28940ec4332ecb1766e95d5b2d73eba2a2cf3392fa5795bc8a22', 'c147758a0638e860d7cac5bb0a96a2c57a435af0efbae57e1386bbf928546bce'), 'antimicro': ('25093c3f20c2853ecce0c075e91de8ec6ffdabacd3673862ba52794d579a3752', '8ec74c62865cc21a678db6ed4aecf830446f1dc4894273fa35ebf39f677d1587'), 'libgit2-glib-1.0-0': ('a482260d9d8b51152db755cd5bd53e6d170750fd02d11e70e82457c2b8e902d6', 'e95ff7de477df8099ea74e9ba93e6714f813fff288516284dc865efadb3d6356'), 'python3-pycountry': ('14cb2e3b0c1ef4e06ed4e8b02d31320361067487834425776946b25feb1bf5bf', '36ba282284c13791476fefe50a776294e18240284ac76a96bdc44c898604fde3')}
LONGS={'libibverbs-dev': ' libibverbs är ett bibliotek som låter processer i användarutrymmet använda\n RDMA-”verbs” enligt InfiniBand Architecture Specification och RDMA Protocol\n Verbs Specification. Ethernet-kort med iWARP stöder RDMA över\n maskinvaruavlastad TCP/IP, medan InfiniBand är en nätverksteknik med hög\n genomströmning och låg latens. Värdkanaladaptrar för InfiniBand (HCA) och\n iWARP-nätverkskort stöder ofta direkt maskinvaruåtkomst från användarutrymmet\n (förbikoppling av kärnan), och libibverbs stöder detta när det är\n tillgängligt.\n .\n Detta paket behövs för att sammanställa program mot libibverbs1. Det\n innehåller headerfiler och statiska bibliotek (valfritt) som behövs för\n kompilering.', 'libumfpack6': ' Suitesparse är en samling bibliotek för beräkningar med glesa matriser.\n .\n UMFPACK-biblioteket erbjuder en uppsättning rutiner som löser glesa linjära\n system via LU-faktorisering.', 'gnustep-multiarch': ' Detta paket innehåller symlänkarna i GNUstep System Library\n (/usr/lib/arm-linux-gnueabihf/GNUstep) till motsvarande arkitekturoberoende\n kataloger i /usr/share.', 'merkuro': ' Merkuro är ett programpaket som är utformat för att göra det enkelt att hantera dina\n e-postmeddelanden, kalendrar, kontakter och uppgifter. Merkuro hanterar\n lokala och fjärrkonton efter användarens val och håller ändringarna\n synkroniserade mellan din Plasma-dator och din telefon.', 'gnome-shell-extension-dash-to-panel': ' Flyttar Dash till GNOME:s huvudpanel så att programstartarna och\n systembrickan kombineras till en enda panel, liknande den som finns i KDE\n Plasma och Windows 7+.\n .\n En separat docka behövs inte längre för enkel åtkomst till program som körs och favoritprogram.', 'antimicro': ' AntiMicroX är ett grafiskt program som används för att mappa tangenter och\n muskontroller till en spelkontroll. Programmet är användbart för att spela PC-spel\n med en spelkontroll som inte har något inbyggt stöd för spelkontroller. Du kan dock\n använda programmet för att styra alla skrivbordsapplikationer (i en X11-miljö)\n med en spelkontroll.\n .\n https://github.com/AntiMicroX/antimicrox-profiles är ett arkiv för färdiga\n AntiMicroX-profiler som erbjuder praktiska kontrollkonfigurationer som passar\n för spel utan att du behöver ställa in allt själv.\n .\n Använd evtest, eller kanske jstest från joystick-paketet, om du har problem\n med att upptäcka en spelkontroll, dess axlar eller knappar.', 'libgit2-glib-1.0-0': ' libgit2-glib är ett glib-omslagsbibliotek för git-biblioteket libgit2.', 'python3-pycountry': ' Pycountry tillhandahåller ISO-definitioner för länder, underindelningar, språk, valutor och\n skriftsystem och deras översättningar, tagna från paketet iso-codes.\n .\n Detta är Python 3-versionen av paketet.'}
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
  (ROOT/'DDTP-nonqt-review-308.json').write_text(json.dumps(evidence,ensure_ascii=False,indent=2)+'\n')
  print('Requeued',len(jobs),'exact revisions for separate local comparison')
 finally:db.close()
if __name__=='__main__':main()
