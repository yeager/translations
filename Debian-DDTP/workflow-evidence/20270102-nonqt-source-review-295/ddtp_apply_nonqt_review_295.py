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

TEXT={'python3-compizconfig': ('Bindningar till Compizconfig för Python 3', 'Corrected graphics hardware and bindings wording.'), 'libsnappy-java': ('Snappy för Java, snabb komprimerare och dekomprimerare', 'Clarified compression ratio and speed.'), 'libxaw3dxft6t64': ('Utökad version av Xaw3d med stöd för UTF8', 'Corrected font rendering and compatibility terminology.'), 'python3-sipbuild': ('Generator för Python-bindningar till C/C++-bibliotek – byggsystemet', 'Corrected build system script names.'), 'wordnet-base': ('Elektronisk lexikal databas för engelska (grunddata)', 'Corrected lexical database wording.'), 'gnome-shell-extension-autohidetopbar': ('GNOME Shell-tillägg som automatiskt döljer toppraden', 'Corrected extension and overview wording.'), 'python3-pypillowfight': ('Python 3-bindningar till libpypillowfight', 'Corrected image processing library grammar.'), 'libghc-uuid-types-dev': ('Typdefinitioner för universellt unika identifierare', 'Corrected UUID type and conversion wording.')}
PINNED={'python3-compizconfig': ('887e6f7dfc694f67fead5e195ae18ac1ef3d6e82fe3c0ad766d78b9fe4a4004e', '63491229eda49624026c1738d2d7592e7d1b3435ffb1fd3c474fe291c60d98a7'), 'libsnappy-java': ('fc1c753fe692881694d36f8e22220134faf105d31fb02bc8f79a8c067e294ae8', '19c86ea40bbac4bda854efbb56d9a8d8f056c9756476f2a3d9362dd4dd7b110c'), 'libxaw3dxft6t64': ('c83d99ab537b822d8ea63355e122c7dd6a167ebc9c21059513a9c3e0179dfffe', 'd92468ec025dd10387a8a49d037e229d26d67141169ca49415453a594526d351'), 'python3-sipbuild': ('5859fe6dc53cafe6c221c79162150ea0d2a1ccfda6703ea62111114c02756afe', '684f3728c25f18ac15c4cddfbf3c2f42236c6cd72df86a591113c7ef9fae1d32'), 'wordnet-base': ('7c234f336be0b681998b48a85efa2b7811c7b95f1ee0bd3e80d6beed9d964fdc', '283b0119aceaf15548c3b00422953b2a153198c3f28d8fe53b42f53bd7c0fe43'), 'gnome-shell-extension-autohidetopbar': ('aa4350c0b3fe9f4c3faba5a3bb290564acb95fe9edb2f99438cdeab6532f9a3c', '94d0f91762a713be12f78b72660e6246117d641e4fc1881498ea2c7268024e77'), 'python3-pypillowfight': ('1b5cdd248b040c39071409533e86165b7edcab6930670e84d87305c015b8ff21', 'f08ef11f7a354dd6f9723be1512979b57a4856b5320e5bded7dfa30217d595bd'), 'libghc-uuid-types-dev': ('45e1cb16d41f4cd71107b506402236e62e5a66ba21c5d0c5868f9d79cb629987', 'cd81760d67f9a3e69bdf218229c996d8bd14fc517f388287bcfa55e96f3536a0')}
LONGS={'python3-compizconfig': ' Compiz Reloaded är resultatet av att Beryl-projektet och gemenskapen kring\n fönsterhanteraren Compiz återförenats. Det strävar efter att ge en enkel\n och rolig fönstermiljö där grafikhårdvaran kan användas för imponerande\n effekter, hög hastighet och oslagbar användbarhet.\n .\n Detta paket tillhandahåller Python 3-bindningar till Compizconfig-systemet.', 'libsnappy-java': ' Java-portning av Snappy, en snabb komprimerare och dekomprimerare skriven\n i C++ och ursprungligen utvecklad av Google.\n .\n Snappys främsta mål är mycket hög hastighet vid komprimering och\n dekomprimering med rimlig komprimerad storlek. Kompressionsgraden för\n snappy-java är därför måttlig och ungefär densamma som för LZF, från\n 20% till 100% beroende på datamängden.', 'libxaw3dxft6t64': ' Xaw3dxft är en utökad version av Xaw3d som utvecklats inom xpaint med\n stöd för UTF8-inmatning och UTF8-kodning av text samt återgivning av text\n med biblioteket FreeType och TrueType-typsnitt.\n .\n Det bör i huvudsak vara kompatibelt med det ursprungliga Xaw3d-biblioteket,\n utom för teckensnittshanteringen. Allt som använder de gamla rutinerna\n för X11-kärnans teckensnitt bör ersättas med motsvarande FreeType-rutiner.', 'python3-sipbuild': ' SIP är en samling verktyg som gör det enkelt att skapa Python-bindningar\n för C- och C++-bibliotek.\n .\n Modulen sipbuild implementerar SIP:s byggsystem. Den kan användas av\n projektspecifika project.py-skript eller utökas av andra byggsystem.', 'wordnet-base': ' WordNet(C) är ett lexikalt referenssystem på nätet vars utformning\n inspirerats av aktuella psykolingvistiska teorier om människans lexikala\n minne. Engelska substantiv, verb, adjektiv och adverb är organiserade i\n synonymmängder som var och en representerar ett underliggande lexikalt\n begrepp. Olika relationer länkar samman synonymmängderna.\n .\n WordNet utvecklades av det kognitiva vetenskapslaboratoriet vid Princeton\n University under ledning av professor George A. Miller (huvudansvarig\n forskare).\n .\n Ordboksdata och manualer som beskriver dem.', 'gnome-shell-extension-autohidetopbar': ' Detta GNOME Shell-tillägg döljer automatiskt toppraden utom i\n översiktsläget. Det finns också ett alternativ för att visa toppraden när\n muspekaren närmar sig skärmens kant.\n .\n Observera att du måste aktivera tillägget manuellt, exempelvis med\n gnome-extensions-app som ingår i paketet gnome-shell-extension-prefs.', 'python3-pypillowfight': ' Ett mycket enkelt C-bibliotek som innehåller olika algoritmer för\n bildbehandling. Det innehåller Python 3-bindningar som är avsedda att\n arbeta med Pillow-bilder.\n .\n Detta paket installerar biblioteket för Python 3.', 'libghc-uuid-types-dev': ' Detta bibliotek innehåller typdefinitioner för universellt unika\n identifierare och grundläggande konverteringsfunktioner.\n Se <http://en.wikipedia.org/wiki/UUID> för en allmän beskrivning.\n .\n Detta paket tillhandahåller ett bibliotek för programmeringsspråket Haskell.\n Se http://www.haskell.org/ för mer information om Haskell.'}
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
  (ROOT/'DDTP-nonqt-review-295.json').write_text(json.dumps(evidence,ensure_ascii=False,indent=2)+'\n')
  print('Requeued',len(jobs),'exact revisions for separate local comparison')
 finally:db.close()
if __name__=='__main__':main()
