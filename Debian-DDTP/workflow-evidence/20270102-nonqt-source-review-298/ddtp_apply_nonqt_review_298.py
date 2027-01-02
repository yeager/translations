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

TEXT={'libhsa-runtime-dev': ('HSA Runtime-API och körningsmiljö för ROCm – utvecklingsfiler', 'Corrected compute kernel terminology.'), 'liblablgtk3-ocaml-dev': ('OCaml-bindningar för GTK+ version 3 (utvecklingsfiler)', 'Corrected GTK toolkit grammar.'), 'libmysql-ocaml': ('OCaml-bindningar för MySQL (körningspaket)', 'Corrected MySQL binding and runtime libraries.'), 'ruby-globalid': ('Referera till modeller via URI för Ruby on Rails', 'Corrected global identifier and model references.'), 'tone-generator': ('Trongenerator för telefoni (demon)', 'Corrected telephony tone terminology.'), 'libcec8': ('Bibliotek för kommunikation med USB-CEC-adaptrar (delat bibliotek)', 'Corrected USB-CEC adapter wording.'), 'libghc-base-compat-dev': ('Kompatibilitetslager för base', 'Clarified Haskell CPP compatibility.'), 'node-es6-iterator': ('ECMAScript 6-gränssnitt för iteratorer', 'Corrected iterator abstraction wording.')}
PINNED={'libhsa-runtime-dev': ('d797777fcc1035b3368b9421a5ff21efc81b41125da86df3db21136ceedeec7e', '81ad968376dc9e6721ae9d0acf80fc4215bcb79651d87df6c20e6b94c97d6145'), 'liblablgtk3-ocaml-dev': ('0794873b9b7176257bce9f40ae5d51ebaf1487edbd7507f36498ec65c18e0b11', 'c3ce36812a078229b152bebe650d7cdd49f02cc56ce9cfca75461673549a2a0c'), 'libmysql-ocaml': ('5765a398b503d7b223f7b7a07f149e9b06494d166df8159fb5409ac8f97eec06', 'bd799fda09611ad4a7d0115af7614fa68e9553078c67cd8703078b1532bdc3e3'), 'ruby-globalid': ('2a27f039a367e3c4c11363235005909003395c183690d140928829b232c85827', '6aaa7f250eb9784da33a2ab9cc17f3fcb3107593c89a2428b4962b47b144651c'), 'tone-generator': ('d428ac16775ef6c483bee71058b54e34ce44ae140aef02dff8a4c9f7390c7ddf', '5380e26ebfdd196beb8af0fc38f62ac51c43e65713201ea40c18c9bb28ad4ff2'), 'libcec8': ('2171899935dd7e054d075362bb86d31dc903e42912bb78a3695a3614261dc3e3', '8746c1038e5fd3756bfd7cb5678e299382f7c3178b0d4c87d65871ff504fef09'), 'libghc-base-compat-dev': ('aea6fb2c098d4767097ba671409a775478c62962a3844c2d8ac39b8b527df3e2', '1f99ad173845c44b9f4181bd25c6dbea1e66e62e6d169ed91a24b568a0e488eb'), 'node-es6-iterator': ('c44e373f1f8e8ced9d4169b655b26b195fe77574397b0b178fe0e8c8e5db958d', '1807b8158137f41187efd38bbbf94ff4d85897098a7b817dc182233e696c566c')}
LONGS={'libhsa-runtime-dev': ' Detta bibliotek tillhandahåller API-gränssnitt i användarläge som\n värdprogram behöver för att starta beräkningskärnor på tillgängliga\n HSA ROCm-kärnagenter.\n .\n Detta paket innehåller headerfilerna för utveckling.', 'liblablgtk3-ocaml-dev': ' Detta är OCaml-bindningen för GTK+ version 3. GTK står för GIMP Toolkit,\n en verktygslåda för att skapa grafiska användargränssnitt på flera\n plattformar.\n .\n Detta paket innehåller utvecklingsfilerna för lablgtk.', 'libmysql-ocaml': ' Detta OCaml-bibliotek tillhandahåller ett gränssnitt mot MySQL:s\n C-bibliotek. Det kan användas för att komma åt och ändra MySQL-databaser\n från OCaml-program.\n .\n Detta paket innehåller endast de delade biblioteken med stubbar för\n körning.', 'ruby-globalid': ' Ett globalt ID är en URI som gäller i hela programmet, på formen\n gid://YourApp/Some::Model/id, och som unikt identifierar en modellinstans.\n .\n Det är användbart när du behöver en enda identifierare för att referera\n till olika klasser av objekt. Vid jobbschemaläggning kan du exempelvis\n referera till ett modellobjekt i stället för att serialisera själva\n objektet. Ett annat exempel är en rullgardinsmeny med alternativ som\n omfattar både användare och grupper. Då har du en universell identifierare\n som fungerar för objekt av båda klasserna.\n .\n Detta paket ingår i beroendena för Ruby on Rails-ramverket.', 'tone-generator': ' Tone Generator är en enkel demon som skapar toner för uppspelning av\n DTMF (toner från knappsatsen), indikering av samtalsförlopp och andra\n diverse telefonirelaterade toner.\n .\n Tone Generator behövs av telefonistacken i Lomiri.\n .\n Detta paket tillhandahåller kärndemonen.', 'libcec8': ' Detta bibliotek ger stöd för adaptern Pulse-Eight USB-CEC och annan\n CEC-kompatibel hårdvara, exempelvis Raspberry Pi.\n .\n Detta paket tillhandahåller det delade biblioteket.', 'libghc-base-compat-dev': ' Med detta paket kan du undvika CPP i din kod. Se README på\n <https://github.com/sol/base-compat#readme> för att se vad som omfattas.\n .\n Detta paket tillhandahåller ett bibliotek för programmeringsspråket Haskell.\n Se http://www.haskell.org/ för mer information om Haskell.', 'node-es6-iterator': ' Denna modul tillhandahåller en abstraktion för iteratorer baserad på\n ES6-specifikationen.\n .\n Node.js är en händelsebaserad JavaScript-motor på serversidan.'}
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
  (ROOT/'DDTP-nonqt-review-298.json').write_text(json.dumps(evidence,ensure_ascii=False,indent=2)+'\n')
  print('Requeued',len(jobs),'exact revisions for separate local comparison')
 finally:db.close()
if __name__=='__main__':main()
