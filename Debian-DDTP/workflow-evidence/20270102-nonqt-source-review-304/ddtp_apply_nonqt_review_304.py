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

TEXT={'minisat': ('Snabb och resurssnål SAT-lösare', 'Clarify satisfiability terminology and Swedish grammar.'), 're': ('Russian Anywhere – konverterare för rysk text', 'Use a natural Swedish description of conversion between code pages.'), 'mumble-server': ('Krypterad VoIP-server med låg latens', 'Clarify that the virtual servers have separate users and channels.'), 'pfb2t1c2pfb': ('Konvertera pfb till ett mer komprimerbart format och tillbaka', 'Use consistent capitalization and compression terminology.'), 'gir1.2-ebookcontacts-1.2': ('GObject-introspektion för biblioteket EBook Contacts', 'Clarify library name and GObject introspection terminology.'), 'gir1.2-spelling-1': ('GObject-introspektionsfiler för libspelling', 'Use Swedish compounds for GObject introspection data.'), 'qsynth': ('Grafiskt gränssnitt för MIDI-syntes med FluidSynth', 'Clarify the graphical front end and its current FluidSynth role.')}
PINNED={'minisat': ('2ef35a6484ea24839831ac75ee21b15ac9e3a29cd81456ce942aa2c383cbe217', '330dafe837425702202f69a7cde39ff28f64e18845bfc343bebcaeb4719d589e'), 're': ('acfd0ba33d2b9a26d927aca73c78f3d594b45e690766c410b1cc900857439aa5', '9a34a6310f1fb7022ad75ad48510482d5835304917af8c7e26804fcc409e4c2a'), 'mumble-server': ('5535eb267581e9e775d738209a82f52624e9f633351f3af48f7feb0378e2220f', '6165c1e3044d0964381667866fa0bdeeb878a8539a0f9fedafe75ed263ea9b11'), 'pfb2t1c2pfb': ('125f8e6ef55f9748a58997bc55003bc257cac678af5654340e5bb07dab379579', '781c2e05182d109823a454a53593d019f7f1cbd465c53fd8eaa43b7b538fd06b'), 'gir1.2-ebookcontacts-1.2': ('13487ff60c1a56be6447f3f0c8605800aeebd4a39bea8838cbdf43920a4ec2eb', '591e16eab4c69a80d4e7cd5b42a56526445cc4828a4100cf63e854c3850410e2'), 'gir1.2-spelling-1': ('72d226e8d50fdacbf8be77ea3d427130d6380320c58383f0f4bcbe3acf78cdf9', '2cd66f355b7e285af7616972f089d2443461998af83cb95d0d44cfe45a68e1a6'), 'qsynth': ('37c2fb1ffaa791227aa203f00f87986bf30f70d921d17874709c755a42cd048a', 'd0b27a82845abfe7e840ab97e9f92c3b21014f52b4b3ae9d0410b77b629b1c10')}
LONGS={'minisat': ' Trots att problemet att avgöra om booleska formler är satisfierbara (SAT) är\n NP-fullständigt, kan SAT-lösare ofta lösa detta problem inom en rimlig\n tidsram. Eftersom alla andra NP-fullständiga problem kan reduceras till SAT,\n har lösarna blivit ett verktyg för allmänt bruk för denna typ av problem.\n .\n MiniSat är en enkel SAT-lösare med öppen källkod som utvecklats\n för att hjälpa forskare och utvecklare att komma igång med SAT. MiniSat vann\n alla industriella kategorier i SAT 2005-tävlingen och är en bra utgångspunkt\n både för framtida forskning inom SAT och för applikationer som använder SAT.', 're': ' Russian Anywhere är ett program för avkodning av ryska tecken. Det gör det\n möjligt att konvertera ryska tecken mellan olika kodsidor. Huvudsyftet är att\n konvertera skadade ryska e-postmeddelanden till läsbar form, men det kan också\n användas för att konvertera filer mellan kända och okända kodsidor.', 'mumble-server': ' Mumble-servern är VoIP-serverdelen i Mumble. Mumble-servern\n installeras för hela systemet, men kan också köras av enskilda användare. Varje\n mumble-serverprocess stöder flera virtuella servrar, var och en med sin egen\n användarbas och kanallista.', 'pfb2t1c2pfb': ' Paketet innehåller de två små verktygen pfb2t1c och t1c2pfb. Pfb-filer\n (PostScript Type1) kan konverteras till t1c och tillbaka utan att information\n går förlorad. t1c-filerna har samma storlek men är lättare att komprimera.\n .\n Denna funktion är mycket användbar vid paketering av PostScript Type1-teckensnitt.', 'gir1.2-ebookcontacts-1.2': ' Dataservern, som heter ”Evolution Data Server”, ansvarar för att hantera\n kalender- och adressboksinformation.\n .\n Paketet innehåller introspektionsdata för biblioteket libeebook. Det kan\n användas av paket som använder GIRepository-formatet för att skapa dynamiska\n bindningar.', 'gir1.2-spelling-1': ' Ett bibliotek för stavningskontroll i GTK 4 som till stor del bygger på\n stavningskontrollen i GNOME Text Editor och GNOME Builder.\n .\n Detta paket innehåller GObject-introspektionsdata i binärt typelib-format.', 'qsynth': ' QSynth är ett grafiskt gränssnittsprogram (GUI) för FluidSynth, skrivet i C++ med\n Qt-verktygslådan. Så småningom kan det utvecklas till ett program för\n hantering av mjukvarusyntar som gör det möjligt för användaren att styra och\n hantera en rad olika kommandoradsbaserade mjukvarusyntar, men för närvarande\n fungerar det som gränssnitt till FluidSynth (http://www.fluidsynth.org).\n .\n FluidSynth är en kommandoradsbaserad mjukvarusyntes baserad på\n Soundfont-specifikationen.'}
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
  (ROOT/'DDTP-nonqt-review-304.json').write_text(json.dumps(evidence,ensure_ascii=False,indent=2)+'\n')
  print('Requeued',len(jobs),'exact revisions for separate local comparison')
 finally:db.close()
if __name__=='__main__':main()
