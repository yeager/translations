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

TEXT={'libzlcore0.13t64': ('ZLibrary – plattformsoberoende utvecklingsbibliotek (delat bibliotek)', 'Corrected Swedish terminology, grammar and source meaning.'), 'orthanc': ('Lättviktig RESTful DICOM-server för medicinsk avbildning', 'Corrected Swedish terminology, grammar and source meaning.'), 'erlang-p1-stringprep': ('Erlang-gränssnitt till stringprep', 'Corrected Swedish terminology, grammar and source meaning.'), 'kiten': ('Referens- och studieverktyg för japanska i KDE', 'Corrected Swedish terminology, grammar and source meaning.'), 'libjetty9-java': ('Java-servletmotor och webbserver – kärnbibliotek', 'Corrected Swedish terminology, grammar and source meaning.'), 'gnome-calls': ('Ring och ta emot PSTN-samtal', 'Corrected Swedish terminology, grammar and source meaning.'), 'pgbackrest': ('Tillförlitlig säkerhetskopiering och återställning för PostgreSQL', 'Corrected Swedish terminology, grammar and source meaning.'), 'python3-jupyterlab-server': ('Baskomponent för att skapa JupyterLab-program', 'Corrected Swedish terminology, grammar and source meaning.'), 'ksudoku': ('Sudokospel och sudokulösare', 'Corrected Swedish terminology, grammar and source meaning.'), 'libavahi-client-dev': ('Utvecklingsfiler för Avahis klientbibliotek', 'Corrected Swedish terminology, grammar and source meaning.')}
PINNED={'libzlcore0.13t64': ('7ae82fcba844cf915a92685140cbad8cea1fb6207f4672abcc9c244afabd98d4', '256cd2008c36cf695f6e07dbd3028485a59b30fa7ace806c47a6aba8ab9ea411'), 'orthanc': ('08fb9791115faad198a1e7d0ab3a635109eeaa550f93bac1af615c767f22b6fb', '4e2c5c259da29e1dbdf0083d1f44592d31e1397cc26653a48d4ac222f5206d43'), 'erlang-p1-stringprep': ('b1fa4581d3d265ef7a7f9a99360dd31b62ea8bf1ae442687c895574a88a2cfe5', '3e96da5d5dd2054f2fa1f6aa44a4b951c2a1aa60d375b2f55bac4838965803e4'), 'kiten': ('afc2789baab704e27dfc9583100d0a5781449204e816ff40ecc95c4faa8f051e', '69e128fedee723345ebd73c000290ca2d7c271cfaedd7cb2770aac4089f939e2'), 'libjetty9-java': ('cc2f947017c5384a46f883b04b5194064fc41885b53b1ab62caa07708d235491', '4c2655b195a6af75108cc2929e8f6909b4f44f995a9bff60d4a5c13b0e7f65d9'), 'gnome-calls': ('109abb615989dde4dc1f296bce5da0bd37826ec3bcc6675909a6c1397fd25606', 'de2761eba621245306b05830ab3b5c67f364b2d7ca71d6f63499cb0daf0df3c4'), 'pgbackrest': ('a45cb21545be1091c8b6ea19f59a0dfe4fb5cefd9a0d4e906667a5e2f487be5d', 'fbb8539493dd66a28bcd67c879009c60d5addab638e99da93b9450f01d6d5e7b'), 'python3-jupyterlab-server': ('72d5c7f4d2b91740693290556c3fbff0c9c7577726d376ef247027cecf548cda', '5c0aa011da5c96ce07748427d150eadd8ea1b1d4e1f35db5e30dbae2a31ee6bb'), 'ksudoku': ('a2b58d1262aaa7fb73b291e4392fc4a90ee8409f4e762fe2ddb6f385c65eac61', '846d5a92e56048ce654d68e421425d547bb534bb6fb5754d002ae8a298f206a5'), 'libavahi-client-dev': ('a3728467c08a427633b9240d602247f63d273c1a5b0edb46d3d2884ea40f6efd', 'bf602d454159d23851d45bfdbd9879a13ec3d3f8be4c2facb794822371a83231')}
LONGS={'libzlcore0.13t64': ' Detta är kärnan i ZLibrary, biblioteket som e-boksläsaren fbreader bygger på.\n .\n ZLibrary är ett plattformsoberoende bibliotek för att bygga program som körs\n på stationära datorer med Linux eller Windows samt på olika Linux-baserade\n handdatorer.', 'orthanc': ' Orthanc syftar till att tillhandahålla en enkel men kraftfull DICOM-server för\n medicinsk avbildning. Orthanc kan förvandla vilken dator som helst med Windows\n eller Linux till ett leverantörsneutralt arkiv, med andra ord ett litet\n PACS-system. Arkitekturen är lättviktig och kräver därför varken komplicerad\n databasadministration eller installation av tredjepartsberoenden.\n .\n Det som gör Orthanc unikt är att det tillhandahåller ett RESTful API. Tack\n vare denna funktion går det att styra Orthanc från valfritt programspråk.\n DICOM-taggarna för lagrade medicinska bilder kan hämtas i JSON-format. Orthanc\n kan dessutom generera vanliga PNG-bilder i realtid från DICOM-instanser.\n .\n Orthanc låter användarna fokusera på innehållet i DICOM-filerna och döljer\n komplexiteten i DICOM-formatet och DICOM-protokollet.', 'erlang-p1-stringprep': ' Biblioteket skrevs för ejabberd, som fortfarande använder det. Det bröts ut\n till ett eget projekt för att följa Erlang/OTP:s riktlinjer.', 'kiten': ' Kiten är en samling referensverktyg och studiehjälpmedel för japanska i KDE,\n däribland en japansk-engelsk ordbok, en kanjiordbok och ett\n kanjifrågesportspel.\n .\n Detta paket ingår i KDE:s utbildningsmodul.', 'libjetty9-java': ' Jetty är en HTTP-servletserver med öppen källkod, skriven i 100 % Java. Den är\n utformad för att vara lättviktig, högpresterande, inbäddningsbar, utbyggbar\n och flexibel, vilket gör den till en idealisk plattform för att hantera\n dynamiska HTTP-förfrågningar från alla Java-program.\n .\n Detta paket innehåller kärnbiblioteken.', 'gnome-calls': ' Ett grafiskt GTK+-gränssnitt för PSTN-samtal med ModemManager.\n .\n Förutom telefonsamtal hanterar det även USSD.\n .\n Det fungerar på stationära datorer men anpassar sig också till små\n skärmstorlekar på smarttelefoner och andra mobila enheter.', 'pgbackrest': ' pgBackRest är ett enkelt och tillförlitligt system för säkerhetskopiering och\n återställning av PostgreSQL som sömlöst kan skalas upp till de största\n databaserna och arbetsbelastningarna.\n .\n Detta paket innehåller alla nödvändiga binärfiler, skript och bibliotek.', 'python3-jupyterlab-server': ' Innehåller basklassen för att bygga ett JupyterLab-program som tillhandahåller\n en tjänst via en server.\n .\n Detta paket installerar biblioteket för Python 3.', 'ksudoku': ' KSudoku är ett sudokospel och en sudokulösare med stöd för en rad varianter av\n 2D- och 3D-sudoku. Förutom att spela sudoku kan det skriva ut sudokublad och\n hitta lösningen på alla sudokuproblem.\n .\n Detta paket ingår i KDE:s spelmodul.', 'libavahi-client-dev': ' Avahi är ett helt LGPL-licensierat ramverk för tjänsteupptäckt med\n multicast-DNS. Det gör det möjligt för program att publicera och upptäcka\n tjänster och värdar i ett lokalt nätverk utan särskild konfiguration. Du kan\n till exempel ansluta till ett nätverk och genast hitta skrivare att skriva ut\n på, filer att titta på och personer att prata med.\n .\n Detta paket innehåller headerfilerna för Avahis C-API, som gör det möjligt att\n integrera stöd för mDNS/DNS-SD i ditt program.'}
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
  (ROOT/'DDTP-nonqt-review-334.json').write_text(json.dumps(evidence,ensure_ascii=False,indent=2)+'\n')
  print('Requeued',len(jobs),'exact revisions for separate local comparison')
 finally:db.close()
if __name__=='__main__':main()
