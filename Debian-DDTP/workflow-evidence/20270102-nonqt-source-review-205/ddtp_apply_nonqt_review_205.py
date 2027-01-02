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

TEXT={'libdigest-sha-perl': ('Perl-tillägg för SHA-1/224/256/384/512, SHA-512/224 och SHA-512/256', 'Corrected message-digest and partial-byte terminology.'), 'libpod-readme-perl': ('Perl-modul för att konvertera POD till en README-fil', 'Corrected Swedish grammar and POD terminology.'), 'pflogsumm': ('Sammanfattning av Postfix loggposter', 'Clarified activity summary wording.'), 'xenstore-utils': ('Kommandoradsverktyg för XenStore i Xen', 'Clarified interdomain status and configuration communication.'), 'conky-std': ('Konfigurerbar systemövervakare (standardversion)', 'Corrected desktop root window and retained feature names.'), 'courier-base': ('Couriers e-postserver – bassystem', 'Preserved Courier product identifiers and corrected protocol and TLS wording.'), 'mariadb-server-compat': ('MySQL-kompatibilitetslänkar till binärfiler och skript i mariadb-server', 'Clarified legacy binary names.'), 'python3-threadpoolctl': ('Python-hjälpmedel för trådbibliotek (BLAS, OpenMP)', 'Corrected nested parallelism and oversubscription terminology.')}
PINNED={'libdigest-sha-perl': ('ba347eea67e4aa8a89eb9fe4cee4acb329fe07a32fc980e32c5045e73058eddd', '38ae26e2d996185f99fe65831a0a06f47f492bfa2ed1a26b2fc4b8d08f86cc9c'), 'libpod-readme-perl': ('d0b08e46b36ffed6d27d049d6dfb081478d53b11624f21e5a8e1030fd1f596ca', '8c8ee92fc2e1863a9fee4d575a64c771c24db883b241f370f4266b9bd83990ac'), 'pflogsumm': ('8dbaec99aded1ff7e3488fe13484ef9cef6c3920d477cfa6da9199a1ae23e42a', '1df15463977af942fc4ad35c68a6c9420af44ca34208e05ccc34e80106e79c54'), 'xenstore-utils': ('557f959862bc2161da780a8e2c8630376fb49b36eba5f453c8a768d5b859e374', 'ef64c8bfd1571372105e7c1306d15a488075e1b0e249e27331623af2fa28ea94'), 'conky-std': ('e7ad749eedf6878f21884ed88524249c3549254b4b922b65147bb4980a1b94d5', 'aedc3ccea5b59ab8e19a4b72e329a4a09e5f2670e11f8a081fba8dcd3b92f246'), 'courier-base': ('22673cfaf3e3c812676a1649a3f1cf97f2447a4c6ca9df60d4c9e255b467f688', '42d2dec4e10766eaf3747fa795853314b0a8c0f95c046516d74069fce4a58ce6'), 'mariadb-server-compat': ('0b21637cee655b35480ee317f3f4d0108c816c6cb4660e9ef28372f2cebd0bb8', '24f1284a8b4e16d07e5a81778fa7c70aa9126ac6d6e075b3c6b899c5c7905ee8'), 'python3-threadpoolctl': ('7b7cb535cdf3ed75c863ebb0acac60b4966c051c1fedad59fa1834ec7cbacea2', '962f0435f550234f63c680146a1f5084037eb6fa680da2c817c2fe7de5220c9d')}
LONGS={'libdigest-sha-perl': ' Digest::SHA är en fullständig implementation av NIST Secure Hash\n Standard. Det ger Perl-programmerare ett enkelt sätt att beräkna\n meddelandesammandrag med SHA-1, SHA-224, SHA-256, SHA-384, SHA-512,\n SHA-512/224 och SHA-512/256. Modulen kan hantera alla typer av indata,\n även data som består av delar av byte.', 'libpod-readme-perl': ' Pod::Readme är inte längre en underklass till en POD-tolkningsmodul.\n Det är i stället ett enkelt POD-filter.\n .\n Modulen låter författare märka ut delar av POD som enbart ska tas med i,\n eller uteslutas från, README-filen. Den låter dem också ta med delar av\n en annan fil, till exempel en separat ChangeLog.', 'pflogsumm': ' pflogsumm är avsett att ge en översikt över Postfix aktivitet, med\n tillräckligt mycket detaljer för att uppmärksamma administratören på\n möjliga problem.', 'xenstore-utils': ' Detta paket innehåller kommandoradsverktyg för interaktion med XenStore.\n .\n XenStore är en delad databas som används för kommunikation av\n konfigurations- och statusinformation mellan domäner. Alla domäner på\n samma Xen-värd har åtkomst till den. Se https://wiki.xen.org/wiki/XenStore\n för mer information.\n .\n Vanligen används verktygen av Xen-verktygsuppsättningen som körs i\n domain0 (eller en drivrutinsdomän), men de kan också användas i en\n gästdomän för att stödja lokala skript som vill kommunicera via XenStore.', 'conky-std': ' Conky är en systemövervakare som kan visa nästan vad som helst, antingen\n i skrivbordets rotfönster eller i ett eget fönster. Conky har många\n inbyggda objekt och kan även köra externa program eller skript, antingen\n externt eller via inbyggt Lua-stöd.\n .\n Paketet är en lämplig kompromiss för de flesta användare som inte behöver\n specialfunktioner. Det stöder följande.\n .\n Wayland, X11, XDamage, XDBE, Xft, MPD, MOC, matematik, hddtemp, portmon,\n trådlöst nätverk, ncurses, apcupsd, I/O-statistik, argb och Lua.', 'courier-base': ' Courier är en integrerad e-post- och grupprogramserver vars\n e-postöverföringsagent (MTA) bygger på öppna standardprotokoll som ESMTP,\n IMAP, POP3, LDAP, TLS och HTTP. Courier tillhandahåller ESMTP, IMAP,\n POP3, webbmail och e-postlisttjänster inom ett enda sammanhållet ramverk.\n .\n Paketet innehåller funktionalitet som behövs av alla Courier-paket, såsom\n vissa konfigurationsfiler, hjälpprogram och Couriers TCP-serverdemon.\n .\n Courier använder ett TLS-omslutningsprogram som heter couriertls i\n stället för att bädda in TLS-stöd i de olika programmen. Paketet\n innehåller också en standarduppsättning betrodda X.509-rotcertifikat.', 'mariadb-server-compat': " Paketet innehåller länkar och binärfiler som behövs av MySQL-inriktade\n verktyg som också fungerar med MariaDB.\n .\n Paketet är också användbart för dem som byter från MySQL till MariaDB\n och vill fortsätta använda äldre binärnamn som 'mysqld' i stället för\n de nya namnen, såsom 'mariadbd'.", 'python3-threadpoolctl': ' Thread-pool Controls tillhandahåller Python-hjälpmedel för att begränsa\n antalet trådar i trådpoolerna hos vanliga inbyggda bibliotek för\n vetenskaplig databehandling och datavetenskap, exempelvis BLAS och OpenMP.\n .\n Finjustering av den underliggande trådpoolens storlek kan vara användbar\n vid nästlad parallellism för att minska risken för överteckning av\n trådar.'}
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
  (ROOT/'DDTP-nonqt-review-205.json').write_text(json.dumps(evidence,ensure_ascii=False,indent=2)+'\n')
  print('Requeued',len(jobs),'exact revisions for separate local comparison')
 finally:db.close()
if __name__=='__main__':main()
