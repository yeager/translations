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

TEXT={'libdatetime-event-ical-perl': ('Perl-tillägg till DateTime för återkommande händelser enligt RFC2445', 'Corrected recurrence terminology.'), 'libfile-nfslock-perl': ('Perl-modul för låsning med eller utan NFS', 'Clarified locking concept and file status.'), 'aspell-da': ('Den omfattande danska ordboken (DSDO) – aspell', 'Corrected Danish dictionary grammar and emphasis.'), 'itstool': ('Verktyg för att översätta XML-dokument med PO-filer', 'Clarified XML translation and message separation.'), 'libprrte5': ('PMix referenskörtidsmiljö – bibliotek', 'Corrected runtime environment name.'), 'libdd-plist-java': ('Java-bibliotek för arbete med egenskapslistor', 'Corrected property list grammar.'), 'libsdl3-image0': ('Bibliotek för bildinläsning till Simple DirectMedia Layer 3', 'Corrected SDL surface terminology.'), 'libsdl3-ttf0': ('TrueType-typsnittsbibliotek för Simple DirectMedia Layer 3', 'Corrected FreeType wrapper description.')}
PINNED={'libdatetime-event-ical-perl': ('dcdd61a7a3002bac03be1f484294ae0dc9378c8d35f780b0605e5b45024696e0', 'f09f26094fa4cff1bea9d0f48e2041208be3174f1c9e6fef4471b2ea2e888e28'), 'libfile-nfslock-perl': ('5a9c1024365f7424f1793dec74a45cd6c422ccd7c7a979945188e7e84c3e7865', 'd444d76791470af8f74104cbe4ffc3553dcf984ed12e405b21a348e15f048411'), 'aspell-da': ('8e26b6b60d2ccc7b02939453bfae24f9cb2c85b854c3c1fa916dd3aa5ad60159', '410e0f1101a2e4a2e215396afff3b90db1171dd014fe75991395608ddef21e77'), 'itstool': ('bfe202ebf3325de37ed20445605cc6464e26c53997b46bec6ad97f06106b6bc1', '40d96b7e7115270864f6b8ebf8a534a486b7e065efed2a7bbf6521aa8993b73d'), 'libprrte5': ('2cb2af765291c0804d7fbae27b19c6ae8cdf667c40dcb207e904d648fe1f6872', '286c937f7c2d3c5a0b98ff98ac322ca9d87ffac0110e2f036224dbcb1e733ed9'), 'libdd-plist-java': ('7e7270e1e8b99f5a60ef213436033c8ce932c2d63c8a0bf7f5bdbfcad9e3d528', 'c63ba8a79bc4739074cced60933c6b113734095c4979fd10240f9844debbb085'), 'libsdl3-image0': ('ab6f5d060f609679c909ef385c8f6cd6c6b58a60bab5c21e59057eeef463a3b9', '30210ad8f395d91da8401351c154817c8cb3054a72cb77c4e0e158a1990f1880'), 'libsdl3-ttf0': ('cfc6ceeb92b0088ade71df7cc564aa6550972ee6c7fef056d6ad328ce680da91', '6af08b2714ab7da633aa7c8fa8118e82b9b255e93c5da7cfeb009a2ac89b6ccd')}
LONGS={'libdatetime-event-ical-perl': ' DateTime::Event::ICal är en Perl-modul som tillhandahåller praktiska\n metoder för att enkelt skapa DateTime::Set-objekt för återkommande\n händelser enligt RFC2445, exempelvis ”sista fredagen i mars”.', 'libfile-nfslock-perl': ' Programmet bygger på att skapandet av hårda länkar till filer är en\n atomär operation över NFS. Konceptet nämndes i Mail::Box::Locker. Vissa idéer\n kommer därifrån, särskilt att skapa en slumpmässig lokal fil, skapa en hård\n länk från en gemensam fil till den lokala filen och sedan kontrollera\n nlink-statusen.\n .\n File::NFSLock är avsett att vara lätt, generellt användbart och snabbt.', 'aspell-da': ' Den omfattande danska ordboken (DSDO) är en fri ordbok för dansk\n stavningskontroll som publiceras av Skaane Sjaelland Linux User Group\n (SSLUG). Det som skiljer den från de flesta andra ordböcker är att den i\n huvudsak är resultatet av en omröstning bland korrekturläsarna.\n Redaktionsgruppen har _inte_ korrekturläst alla ord i ordboken, men\n vägleder korrekturläsarna och håller reda på ordbokens övergripande status.\n .\n Detta är den danska ordboken för att kontrollera och rätta stavningen i\n danska texter med aspell.', 'itstool': ' ITS Tool låter dig översätta XML-dokument med PO-filer. Regler från W3C\n Internationalization Tag Set (ITS) avgör vad som ska översättas och hur\n det ska delas upp i meddelanden i PO-filer.\n .\n ITS Tool gör XML-dokument översättningsbara via PO-filer genom att tillämpa\n standardregler för ITS och tilläggsregler som är specifika för ITS Tool.\n ITS ger också författare ett branschstandardiserat sätt att åsidosätta\n översättningsinformation i sina dokument, exempelvis om ett visst element\n ska översättas.', 'libprrte5': ' Detta är OpenMPI-implementationen av referenskörtidsmiljön för Process\n Management Interface (PMI) Exascale (PMix).', 'libdd-plist-java': ' Detta bibliotek gör det möjligt för ett Java-program att hantera\n egenskapslistor i olika format. Egenskapslistor är filer för att lagra\n användarinställningar och serialiserade objekt. De har sitt ursprung i\n programmeringsmiljön NeXSTEP och är nu en grundläggande del av\n Cocoa-ramverket (OS X och iOS) samt GNUstep-ramverket.', 'libsdl3-image0': ' Detta är ett enkelt bibliotek för att läsa in bilder i olika format som\n SDL-ytor. Det stöder formaten BMP, GIF, JPEG, LBM, PCX, PNG, PNM, TGA,\n TIFF, WEBP, XPM och XV.\n .\n Detta paket innehåller det delade biblioteket.', 'libsdl3-ttf0': ' Ett omslag kring biblioteket FreeType 2.0 som gör det möjligt att använda\n TrueType-typsnitt för att återge text i SDL-program.\n .\n Detta paket innehåller det delade biblioteket.'}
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
  (ROOT/'DDTP-nonqt-review-280.json').write_text(json.dumps(evidence,ensure_ascii=False,indent=2)+'\n')
  print('Requeued',len(jobs),'exact revisions for separate local comparison')
 finally:db.close()
if __name__=='__main__':main()
