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

TEXT={'texlive': ('TeX Live – ett urval av TeX Live-paket', 'Clarify the selection of TeX Live packages.'), 'sysuser-helper': ('Intern implementationsdetalj för dh-sysuser', 'Use natural configuration parser terminology.'), 'ack': ('Grep-liknande program för stora källkodsträd', 'Correct grammar and preserve backup files.'), 'virt-p2v': ('Konverterare från fysisk till virtuell maskin', 'Clarify the graphical conversion interface.'), 'nicotine': ('Grafisk klient för Soulseeks peer-to-peer-nätverk', 'Clarify the free open-source alternative.'), 'displaycal': ('Grafiskt användargränssnitt för Argyll CMS', 'Use natural Swedish colour management terminology.'), 'libmupdf28.2': ('Delat bibliotek för PDF-visaren MuPDF', 'Distinguish the MuPDF viewer from its libraries.'), 'python3-pygit2': ('Pythonbindningar för libgit2 (Python 3-modul)', 'Correct Python implementation names.'), 'dolphin-nextcloud': ('Nextcloud-integration för Dolphin', 'Preserve the Nextcloud product name and synchronization meaning.'), 'needrestart-session': ('Kontroll av processer som behöver startas om i användarsessioner', 'Clarify the user-session notification.')}
PINNED={'texlive': ('f5847444ff99818cd5a75d291248efb4eb84ab9ebf9662601cde4611498fc968', 'f09c7443a85b76cd08abc326dc71a3b81547b424f0b91f0572354d91946ed1ae'), 'sysuser-helper': ('edacb20ac9b9655d08082703a6476b12ab8350fb9ca82477b67d0dab3175ebfe', '9340abf6df2f93d13fa568c9983c73813b2431b5a54e881009618046253f2c39'), 'ack': ('c319b995d4fa051d6e834a8ae167ba2c182f7b44eb4d6b5fa141f57882966281', 'f9318d1fe5301556f80c0c5ad4b03124b70595ad8f665b91b5a89e978cc976d2'), 'virt-p2v': ('4ba00835615b809411e41caf51b750c5669ad46ddd49b84b2831b25512e6be78', 'f5f895e14df1623f6a2973f2cc1c41d890c381c81a3bb74de7df81fa60424e5f'), 'nicotine': ('5b61fc142a4fd1d2a3dbbaa03a26c33f9f6c1a7bf73ab8d33b757682c77efb63', 'e0a3b3ac51e57d16831c15d162207783c229008d687f9590c256649b21fc5458'), 'displaycal': ('e79ae5d348e0d9660e6ec20d0e9cc2fbb8afcfcf50ac9009bb39ec6e441173c8', '52a742c8ca439fb6ab0a18ab269db8659cafc076481b6f56002d13c5db6e12f8'), 'libmupdf28.2': ('c69e9aa2e4f330fee07832e22336fb2a457bc6f89f6219ff11c5789f5f41b7c3', '3a99932565824332daf0ca09ce8f897f0f60fa98d876aff82eb4bf9d0cdf1035'), 'python3-pygit2': ('e17a6f9539b1cb4139a338cdd7671618cee1095f652440c895103360b41a1b0b', 'faaa5ef4d04583d472979b10a2bd9b299b7ce448f53ea152e181605293c8b783'), 'dolphin-nextcloud': ('ef8aceff19e60a7d09624c1cc69175debba46f936ac46447c65bfa429fbf817f', 'ea1762d8bf9307ccbca2d55be3c5ca91cf595745f605149d566cc7df4d694064'), 'needrestart-session': ('c6c5d39485a6d16a6d811662e83230d16908fed81261105c5af9a7c77256b136', '93a320a5dd393cbab2e59056876d4e16cf8d5e23f5778bc1afb9458bcd9c5362')}
LONGS={'texlive': ' TeX Live-programdistributionen erbjuder ett komplett TeX-system. Den omfattar\n program för typesättning, förhandsgranskning och utskrift av TeX-dokument på\n många olika språk, samt en stor samling TeX-makron och teckensnittsbibliotek.\n Detta metapaket innehåller ett lämpligt urval av TeX Live-paketen som bör räcka för\n de vanligaste uppgifterna. Distributionen innehåller också omfattande allmän\n dokumentation om TeX, samt dokumentation som medföljer de inkluderade\n programpaketen.', 'sysuser-helper': " sysuser-helper tillhandahåller minsysusers, en parser för sysusers.d(5)-konfigurationsfiler\n som används som reservkod av dh-sysuser-paketet. Det kan också tillhandahålla\n kod för att utföra ytterligare funktioner för dh-sysuser-paketets räkning. Denna\n separering gör det möjligt för paket att dra nytta av förbättringar eller\n korrigeringar i 'dh-sysuser' utan att behöva byggas om.\n .\n Detta paket är en implementeringsdetalj för 'dh-sysuser'. Inga antaganden om\n dess innehåll kan göras.", 'ack': ' Ack är utformat som ett alternativ till 99% of av greps användningsområden.\n ack är intelligent när det gäller vilka filer det söker efter. Det känner till\n vissa filtyper, baserat på både filändelsen och, i vissa fall, filens\n innehåll.\n .\n Ack ignorerar säkerhetskopior och filer under CVS- och .svn-kataloger. Det\n markerar också träffar så att du kan se var träffen fanns. Ack använder\n reguljära uttryck i Perl.', 'virt-p2v': ' Virt-p2v är ett grafiskt gränssnitt (GUI) för att konvertera en fysisk maskin så att den\n kan köras som en virtuell maskin på KVM.', 'nicotine': ' Nicotine+ syftar till att vara ett trevligt alternativ med fri och öppen\n källkod (FOSS) till den officiella Soulseek-klienten, som erbjuder\n ytterligare funktionalitet samtidigt som den håller sig uppdaterad med\n Soulseek-protokollet.\n .\n Nicotine+ använder GTK för sitt grafiska användargränssnitt och är skrivet i\n Python.', 'displaycal': ' Kalibrerar och karakteriserar bildskärmar med hjälp av en hårdvarusensor som\n drivs av färghanteringssystemet med öppen källkod Argyll CMS. Stöder\n installationer med flera bildskärmar och en rad olika inställningar, såsom\n anpassningsbar vitpunkt, luminans, svartnivå, tonresponskurva samt skapande av\n matris- och uppslagstabell-ICC-profiler med valfri färgskalekartläggning.\n Kalibreringar och profiler kan verifieras genom mätningar, och profiler kan\n installeras för att göra dem tillgängliga för program med färghantering. Profilinstallation kan använda Argyll CMS, Oyranos och/eller\n GNOME Color Manager om tillgängligt, för flexibel integration.', 'libmupdf28.2': ' MuPDF är en lättviktig PDF-visare och verktygssamling skriven i portabel C. Den\n kan också läsa XPS-, OpenXPS- och ePub-dokument.\n .\n Detta paket innehåller de delade biblioteken libmupdf och libmupdfcpp.', 'python3-pygit2': ' Modulen Pygit2 tillhandahåller en uppsättning Python-bindningar till det\n delade biblioteket libgit2. libgit2 implementerar kärnan i Git. Pygit2\n fungerar med CPython och PyPy.\n .\n Detta paket innehåller Python 3-modulen.', 'dolphin-nextcloud': ' Nextclouds skrivbordsapp låter dig alltid ha dina senaste filer var du än\n befinner dig. Ange bara en eller flera mappar på den lokala maskinen till och\n en server att synkronisera till. Du kan konfigurera fler datorer att\n synkronisera till samma server och alla ändringar i filerna på en dator överförs automatiskt och tillförlitligt\n till de andra.\n .\n Dolphin Nextcloud är ett tillägg som integrerar Nextcloud-webbtjänsten med din\n Plasma Desktop (KDE).', 'needrestart-session': ' needrestart kontrollerar vilka processer som behöver startas om efter\n uppgraderingar av bibliotek. needrestart-session meddelar användarsessioner\n om deras föråldrade processer efter\n systemuppgraderingar.'}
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
  (ROOT/'DDTP-nonqt-review-319.json').write_text(json.dumps(evidence,ensure_ascii=False,indent=2)+'\n')
  print('Requeued',len(jobs),'exact revisions for separate local comparison')
 finally:db.close()
if __name__=='__main__':main()
