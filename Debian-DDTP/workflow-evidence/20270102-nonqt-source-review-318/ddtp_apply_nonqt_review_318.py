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

TEXT={'fonts-gfs-solomos': ('Antikt grekiskt snedställt typsnitt', 'Distinguish a printed type specimen from the typeface.'), 'libapache2-mod-jk': ('Anslutningsmodul för Apache 2 till Tomcats Java-servletmotor', 'Clarify the direction of the Apache to Tomcat connector.'), 'libenet7': ('tunt nätverkskommunikationslager ovanpå UDP', 'Use lobbyhantering for handling network lobbies.')}
PINNED={'fonts-gfs-solomos': ('88d65f91731d45764bae0d48f9e24b123a8bc740504db89a246b8f0e5617078e', '3a75ca16f5954119408dbbb0f642187106bb00934b802633813c00d86373eca6'), 'libapache2-mod-jk': ('abb0c795f696ea13624578cdaad40e4d00ae7eaf72145a21d7dae4af8a3a6aa4', 'b0836c36214aed4015717aef69d672878d51d3dc3942aac805eec3e0fc4542db'), 'libenet7': ('df0e7cde67727fa7a715dd72c91429781680dbe2ed8df85ef2cc46825dff3024', '137606cb136825947321e034b55c36e6b847932ef39f53c2b008cdaa9ef98621')}
LONGS={'fonts-gfs-solomos': ' Från mitten av 1800-talet introducerades ett kursivt typsnitt med många\n kalligrafiska inslag i grekisk tryckkonst. Dess ursprung är okänt, men det var\n nästan säkert en produkt av ett tyskt eller italienskt typsnittsföretag. I\n det första typsnittsprovet som trycktes i Grekland av typsnittsskäraren K.\n Miliadis (1850) listades typsnittet anonymt tillsammans med andra typsnitt på\n 11 punkter, och i Gr. Doumas odaterade typsnittprov framträdde det som ”11pt\n Greek inclined”. Under större delen av andra hälften av seklet användes\n typsnittet flitigt som kursiv stil för att betona ord, meningar eller utdrag.\n År 1889 tog typsnittsprovet i folioformat från Anestis Konstantinidis förlag,\n tryckeri och stilgjuteri också upp typsnittet som ”Greek inclined [9 & 12 pt]”.\n .\n Den överdrivet kalligrafiska stilen hos tecknen, i kombination med de branta\n och obekväma sneda versalerna, var dock inte populär under 1900-talet och\n typsnittet överlevde inte den mekaniska typsnittsskärningen och gjutningen.\n Typsnittet har återupplivats digitalt, som en del av vår typografiska\n tradition, av George D. Matthiopoulos och ingår i GFS typsnittsbibliotek under\n namnet GFS Solomos, till minne av den store grekiske poeten Dionisios Solomos\n från 1800-talet.', 'libapache2-mod-jk': ' Apache Tomcat är referensimplementeringen för Java Servlet- och JavaServer\n Pages (JSP)-specifikationen från Apache Jakarta-projektet.\n .\n Det här paketet innehåller en Apache 2-modul (mod_jk) för att vidarebefordra\n förfrågningar från Apache till Tomcat med hjälp av protokollet AJP 1.3 eller\n 1.4. Den kan kommunicera med Tomcat på den lokala datorn eller med Tomcat på en\n fjärrdator med hjälp av TCP.', 'libenet7': ' ENets syfte är att tillhandahålla ett relativt tunt, enkelt och robust\n nätverkskommunikationslager ovanpå UDP (User Datagram Protocol). Den primära\n funktionen är valfri tillförlitlig leverans av paket i rätt ordning.\n .\n ENet är INTE avsett att vara ett allmänt nätverksbibliotek på hög nivå som\n hanterar autentisering, lobbyhantering, serverupptäckt, komprimering, kryptering och\n andra uppgifter på hög nivå, ofta på applikationsnivå eller beroende av den.'}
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
   row=db.execute("select item from jobs where package=? and source=? and candidate=? and status='assistant_compared'",(name,source,old)).fetchone()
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
     row=db.execute("select release from jobs where package=? and source=? and candidate=? and status='assistant_compared'",(name,source,old)).fetchone()
     assert row
     existing=db.execute('select status,evidence from jobs where package=? and source=? and candidate=?',(name,source,new)).fetchone()
     assert not existing or existing[0]=='superseded',(name,existing and existing[0])
     flag(name,'source_comparison',note,source,old)
     assert db.execute("update jobs set status='superseded',retry=0 where package=? and source=? and candidate=? and status='assistant_compared'",(name,source,old)).rowcount==1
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
  (ROOT/'DDTP-nonqt-review-318.json').write_text(json.dumps(evidence,ensure_ascii=False,indent=2)+'\n')
  print('Requeued',len(jobs),'exact revisions for separate local comparison')
 finally:db.close()
if __name__=='__main__':main()
