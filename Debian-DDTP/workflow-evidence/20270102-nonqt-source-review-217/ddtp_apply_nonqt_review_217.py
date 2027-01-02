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

TEXT={'qpwgraph': ('Användargränssnitt för att styra PipeWires graf', 'Clarified PipeWire graph manager and retained URLs.'), 'r-cran-vctrs': ('Hjälpfunktioner för vektorer', 'Corrected type coercion and size recycling terminology.'), 'r-cran-minqa': ('GNU R-paket för kvadratisk optimering utan derivator', 'Clarified derivative-free quadratic approximation.'), 'w3m-img': ('Verktyg för infogade bilder i w3m', 'Corrected inline image support and terminal wording.'), 'node-prr': ('Node.js-modul för Object.defineProperty() med vanliga standardvärden', 'Preserved Object.defineProperty identifier and Node.js spelling.'), 'r-cran-formula': ('GNU R-paket för utökade modellformler', 'Corrected formula sides and multiple responses.'), 'libjs-three': ('Lättviktigt bibliotek för 3D-grafik', 'Clarified browser graphics API and WebGL.'), 'lua-lgi': ('Lua-brygga till GObject-baserade bibliotek', 'Corrected GObject introspection and dynamic bindings.')}
PINNED={'qpwgraph': ('773e872d48f23f23b7cb63744a8b7e9ec2181ccc6dfab9aeb66dc141e967375d', '5d608ca48e673626c87567aed6a46b8eb4c4b7fb4aee345e4a5ab86d060e4266'), 'r-cran-vctrs': ('197270df8bdbfab72b750323c19164ea5a3a1aa68a331019f2929481f393f79e', 'cce0bd224372141227e0dc3de8c4d6ed95feb10f75d5254f457598c479b697ae'), 'r-cran-minqa': ('33507a8eec558a5bbfb49aa765c715e0ef3a38509f2f77bcb1b9a62de7130301', '0f17004e21b1d15cb4135ed034871e4a9451857893dfc63f3eccce1f8d5e8ecc'), 'w3m-img': ('be3d54ddd9327bce0401f7b632a49db10074eaef3496c97172d03ffab008f594', 'ed4362b4fdc4e9691ff844399fb5492ab81c891a6030edb44921320fa15e351e'), 'node-prr': ('d2a8d43c77eb8862c74b83f31a4a03575ee3d05b4634456a2f4f7d22129b137b', 'ff8aae10e5f6d29c62941406d2b3427a07b2450935b63a1d951d5928232d3413'), 'r-cran-formula': ('7cee730de369245b89b59ef01b14a4e8f1133917db93c9074e4d4d8cccbeb3f3', '097b9d465d23d43d1af0c60149d6870ca42a7368a25550163dfe1aba41353305'), 'libjs-three': ('22684aff88275ef7cba8d393497ac82c7da153402266519b0fcd2847637f44f5', '2b64462184e0ff12eeae3e79f2beb075f4468e2dde11d2e6e83e82ebd0576a55'), 'lua-lgi': ('ebafd1105b5144ae631972100ded690bb96912f883519f01666f70896dbe56af', '5f8e5a7654f46593523e02410c4e1906885e882292de1d17394cafb31b679894')}
LONGS={'qpwgraph': ' qpwgraph är en grafhanterare för PipeWire (https://pipewire.org).\n Det använder Qt:s C++-ramverk (https://qt.io) och bygger till stor del\n på samma idéer som QjackCtl (https://qjackctl.sourceforge.io).', 'r-cran-vctrs': ' Definierar nya begrepp för prototyp och storlek som ger verktyg för\n konsekvent och välgrundad typomvandling och storleksåtervinning. De\n anknyter i sin tur till idéer om typ- och storleksstabilitet som är\n användbara vid analys av funktionsgränssnitt.', 'r-cran-minqa': ' Paketet minqa implementerar derivatfri optimering genom kvadratisk\n approximation via ett gränssnitt till MJD Powells implementationer i\n Fortran.', 'w3m-img': ' w3m-img tillhandahåller verktyg för att visa infogade bilder i w3m på\n terminalemulatorer i X Window System och i Linux bildbuffert.', 'node-prr': ' prr är en Node.js-modul som tillhandahåller en alternativ implementation\n av Object.defineProperty() med förenklade argument.\n .\n Node.js är en händelsebaserad JavaScript-motor för serversidan.', 'r-cran-formula': ' Paketet Formula tillhandahåller infrastruktur för utökade formler med\n flera delar på höger sida och/eller flera svar på vänster sida.', 'libjs-three': ' Ett JavaScript-bibliotek som ger ett högnivå-API för att skapa\n 3D-grafik i webbläsaren med hjälp av WebGL.', 'lua-lgi': ' LGI är en dynamisk Lua-bindning baserad på GObject-introspektion för\n GObject-baserade bibliotek. Den gör det möjligt att använda sådana\n bibliotek direkt från Lua.\n .\n Kända exempel är GTK+, GStreamer och WebKit.'}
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
  (ROOT/'DDTP-nonqt-review-217.json').write_text(json.dumps(evidence,ensure_ascii=False,indent=2)+'\n')
  print('Requeued',len(jobs),'exact revisions for separate local comparison')
 finally:db.close()
if __name__=='__main__':main()
