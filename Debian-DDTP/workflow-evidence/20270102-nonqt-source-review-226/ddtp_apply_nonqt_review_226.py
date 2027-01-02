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

TEXT={'libemail-address-perl': ('Perl-modul för att tolka och skapa adresser enligt RFC 2822', 'Clarified RFC address parsing and object creation.'), 'ruby-mime-types': ('Gissa filers MIME-typ', 'Corrected MIME type detection from filename extensions.'), 'edid-decode': ('Avkoda binär EDID-information från bildskärmar', 'Clarified EDID firmware data and text conversion.'), 'libconfig-grammar-perl': ('Grammatisk konfigurationstolk för användare', 'Corrected grammar parsing and template generation terminology.'), 'libgtkspell3-3-0': ('Stavningskontrolltillägg för GTK+:s TextView-widget', 'Clarified misspelling highlighting and replacement menu.'), 'python3-pystache': ('Python 3-implementering av Mustache', 'Preserved Mustache description and template language meaning.'), 'fonts-comfortaa': ('Stilrent, modernt TrueType-teckensnitt', 'Corrected typeface weights and sans-serif terminology.'), 'libhwloc-dev': ('Hierarkisk vy av datorn – statiska bibliotek och headerfiler', 'Clarified hardware topology and static header files.')}
PINNED={'libemail-address-perl': ('34708e6e13286b117c8a8a1b3e515f19a247436d603712ae8cd01c14cf3011ea', '218a672f653fa194b4d9d208440dcbaac6fdef4ae8a3390b5e6b9c58a89191d9'), 'ruby-mime-types': ('7f7c4e20cb7abc3724dbb6805e4fe0ffbbef950283743f0f8f004ae171e59b25', '3b83e952eb81820cd819755fbfae44c3a0be0289bc24ab6a73ab5d602306a342'), 'edid-decode': ('61c1b975501c0a7e7f66f7c254dc62359f8d44a7ea6a2d03c50278ae3985001b', '915733278d9a59571545026e4c550ac9dc2efc3109cf9c1df9c04a9ff02fcd0c'), 'libconfig-grammar-perl': ('4527a3cac8dcd231a403313a08400bec6d88bc8863c48d442c6b5a7141d77c4a', '459a37253356f15a3d85744f7c0aa8ec63663aab56b89af85d25d7a56af90ce8'), 'libgtkspell3-3-0': ('b36485683dffd9f48b88d2f4c2923a8fa03acc449739d3473342fac6a6da5a5c', '1418b8a589a442f4d526f7ecb7390d9b5a7c9a05d2cf9e71e2b6e4f38bd2296c'), 'python3-pystache': ('82eb5cdb1fc894d8b46d85aa7d15c7067f4b21306790eabccdd3d03744ea4270', '6b4bdd88b11bcb8468d03d6dcfb82977da3f73f3aee72790bdd320c0d05ced15'), 'fonts-comfortaa': ('6b72697ad70f3b89b78a960776279b60bc7ffbca3bf7840bd3b15e6ac354a24a', '3cab62e86ebda87871fdcb8b11450293706e2dce648a5b59e236eb63761a783a'), 'libhwloc-dev': ('b43db9b84a2571ee7b1ecfcf655487c67b2701ec2fc724d003350e13afbc3ed1', '48dfeef4e1b9b3dab7c0f278efa53e5b46534840b90e7d6126c8e64f6e02e0b9')}
LONGS={'libemail-address-perl': ' Email::Address implementerar en fullständig tolk för RFC 2822 som hittar\n e-postadresser i strängar och returnerar en lista med de\n Email::Address-objekt som hittats. Du kan också skapa objekten manuellt.\n Målet är att programvaran ska vara korrekt och mycket, mycket snabb.', 'ruby-mime-types': ' Biblioteket identifierar den sannolika MIME-innehållstypen för en fil\n utifrån filens namntillägg.', 'edid-decode': ' EDID är binär information som kodats i bildskärmens fasta programvara.\n Kärnan gör den tillgänglig via /sys/devices/.../drm/card*/card*/edid.\n edid-decode omvandlar dessa binärdata till läsbar text.', 'libconfig-grammar-perl': ' Config::Grammar är en modul för att tolka konfigurationsfiler.\n Konfigurationen kan bestå av flernivåavsnitt med tilldelningar och\n tabelldata. De tolkade uppgifterna returneras som en hashtabell med hela\n konfigurationen. Config::Grammar använder en grammatik som anges när ett\n Config::Grammar-objekt skapas för att tolka filen och ge användbara\n felmeddelanden vid syntaxfel. Med metoden makepod kan du skapa\n dokumentation av konfigurationsfilens format.\n .\n Metoden maketmpl kan skapa en mall för en konfigurationsfil. Om\n grammatiken innehåller reguljära uttryck blir mallen inte särskilt\n användbar, eftersom Config::Grammar inte kan skapa lämpliga malldata\n från uttrycken. Den besläktade funktionen maketmplmin skapar en minimal\n konfigurationsmall utan exempel, reguljära uttryck eller kommentarer.\n Därmed kan en erfaren användare fylla i konfigurationsdata effektivare.', 'libgtkspell3-3-0': ' GtkSpell markerar felstavade ord i en GtkTextView-widget på samma sätt\n som Microsoft Word och OS X. Om du högerklickar på ett felstavat ord\n visas en meny med föreslagna ersättningar.', 'python3-pystache': ' Pystache är en Python 3-implementation av Mustache.\n Ursprungsversionen av Mustache är ett logikfritt, ramverksoberoende\n mallsystem inspirerat av ctemplate och et. Precis som ctemplate betonar\n Mustache att logik ska skiljas från presentation. Det går inte att bädda\n in programlogik i mallspråket.', 'fonts-comfortaa': ' Detta är ett geometriskt, rundat sans-serif-teckensnitt som påminner om\n Bauhaus men är något modernare. Teckensnittet finns i tre vikter, light,\n regular och bold.', 'libhwloc-dev': ' Hardware Locality (hwloc) ger en portabel abstraktion av moderna\n arkitekturers hierarkiska topologi över olika operativsystem, versioner\n och arkitekturer. Det syftar främst till att hjälpa högpresterande\n datorprogram att samla information om maskinvaran för att kunna utnyttja\n den effektivt.\n .\n libhwloc ger en hierarkisk vy av datorn, NUMA-minnesnoder, socklar,\n delade cacheminnen, kärnor och samtidig flertrådning. Det samlar också\n attribut som information om cacheminne och minne.\n .\n libhwloc stöder äldre kärnor utan topologiinformation i sysfs, med stöd\n för cpusets, frånkopplade processorer och Kerrighed.\n .\n Detta paket innehåller statiska bibliotek och utvecklingsheaderfiler.'}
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
  (ROOT/'DDTP-nonqt-review-226.json').write_text(json.dumps(evidence,ensure_ascii=False,indent=2)+'\n')
  print('Requeued',len(jobs),'exact revisions for separate local comparison')
 finally:db.close()
if __name__=='__main__':main()
