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

TEXT={'compiz-mate': ('OpenGL-fönster- och komposithanterare – fönsterdekoratör för MATE', 'Clarify Swedish terminology, grammar and source meaning.'), 'python3-jupyter-server': ('Serverbakände för Jupyter-protokollet (Python 3)', 'Clarify Swedish terminology, grammar and source meaning.'), 'tomcat11-common': ('Apache Tomcat 11 – gemensamma filer för Servlet- och JSP-motorn', 'Clarify Swedish terminology, grammar and source meaning.'), 'dino-im': ('Modern XMPP-klient', 'Clarify Swedish terminology, grammar and source meaning.'), 'tomcat11': ('Apache Tomcat 11 – Servlet- och JSP-motor', 'Clarify Swedish terminology, grammar and source meaning.'), 'yoshimi-data': ('Förinställningar för Yoshimi', 'Clarify Swedish terminology, grammar and source meaning.'), 'caja-actions': ('Caja-tillägg för att skapa egna åtgärder', 'Clarify Swedish terminology, grammar and source meaning.'), 'libvamp-hostsdk3t64': ('Hjälpbibliotek i C++ för Vamp-värdprogram', 'Clarify Swedish terminology, grammar and source meaning.'), 'python3-json5': ('Hantera data i JSON5-format i Python', 'Clarify Swedish terminology, grammar and source meaning.'), 'python3-jupyter-events': ('Händelsesystem för Jupyter-tillämpningar och -tillägg', 'Clarify Swedish terminology, grammar and source meaning.'), 'lmms': ('Linux Multimedia Studio', 'Clarify Swedish terminology, grammar and source meaning.'), 'gnustep-gui-common': ('GNUstep GUI Library – gemensamma filer', 'Clarify Swedish terminology, grammar and source meaning.')}
PINNED={'compiz-mate': ('9c7688b9abbe183112d9c27b4893b50bd0a744052d5de80836d0c5689d5471b9', '3d95814873e5bac1aba314b8f9d284d6e2a646dd34f1dbb515d162a097facb4b'), 'python3-jupyter-server': ('bb56a6dc326016c58bb0971ec7487a51e3f99cb3b9c1bf19e8208c3a4afe90ff', 'c896dd851e281502c5434b0ec0c38a82aa975c42e80829d6ec471f8d9286d66c'), 'tomcat11-common': ('eb1b0e4a6ca6e10cc3495e302c9269b9caf74bf50b159ac4c521d8ad92db1838', 'ee8a906e6c8ee351af119a9e6545be84651338fd86c09ed792bae32d9cceab29'), 'dino-im': ('1654fa66adc3f31c17b42c8eb03559722e023ead8de66872ed866f8567b6a806', 'a6a1d5d73ad9c0a7670790457bcf3fdacf86fc84964551ca3ae650e18ff4ca13'), 'tomcat11': ('00444cf9b5497d137bd2533e873212aa2baf33de4591f68f16c398983b7bc4ab', '8177809414bd18b8368c3092a83564b363f84de2f7dd1bb8d79351f7f1e55c87'), 'yoshimi-data': ('96886312aa0b2c049950b214847fc93e5c4ce2c0ec000c014f38f8e85275afe5', 'a9694c5287e24c8e318aa27d67c67fa0fd4a357dfa0a92a3d7b7869356d33b61'), 'caja-actions': ('881155511ada4723dbee2b37df90a767fb629c13d3f18bbc7eaa9d5280807471', '5d25a96756cd506f0c483d8562eb23f36dfbff6e8f38dcbd532516e142965a73'), 'libvamp-hostsdk3t64': ('59f129eb1b3781065b020926506ca66823ed833a94938e6269698b7dae431279', '6be4b71765250c1349ddc6f05aa86bfc5ad3456d6f1a58fc6418daf071d2b1db'), 'python3-json5': ('841ba579cfa2a91981048465f447249192efddd9b41042e9e1c1c45e7be5afb9', '29b942a52f388fb215cc124bf43dde7e4343e55a7db3324817592cc8603c0c59'), 'python3-jupyter-events': ('2805389b9cada6a73f583ed69a35b585b061f7a95f0a8a773eef2dcae2fd5715', 'fc152ee9cd4a85612962780165a50167b5b2e85c4108983a212dbb1ce005c79b'), 'lmms': ('2daf8de4e0732c045b9acaf3e8d6df08e72ada23bed344c9a54b62e6562da0c1', 'd9e4acd8e0c7642343e87675a833c8377afe3d1bcc9805a178ca02e06be83b1a'), 'gnustep-gui-common': ('ce59036debd962bd7594fc0dea8f1da00c92ea18910059302878364dc8e53e90', 'ce010c9db0d508d79474571257dd83e5aab332f633300bb91a966a3068a7a1b1')}
LONGS={'compiz-mate': ' Compiz ger liv åt en mängd olika visuella effekter som gör Linux-skrivbordet\n lättare att använda, kraftfullare och mer intuitivt, och mer tillgängligt för\n användare med särskilda behov.\n .\n Detta paket innehåller filer som behövs för att integrera compiz med\n MATE-skrivbordsmiljön.', 'python3-jupyter-server': ' Denna programvarukomponent innehåller serverbakänden för Jupyter-\n webbprogram som Jupyter Notebook eller JupyterLab. Det ger de\n grundläggande tjänsterna, API:er och REST-slutpunkter till dessa program.\n .\n Detta paket installerar biblioteket för Python 3.', 'tomcat11-common': ' Apache Tomcat implementerar specifikationerna för Java Servlet och JavaServer Pages (JSP)\n från Oracle och erbjuder en HTTP-webbservermiljö i ”ren Java” för Java-kod.\n .\n Detta paket innehåller gemensamma filer som behövs av Tomcat11- och\n tomcat11-user-paketen (Tomcat 11-skript och bibliotek).', 'dino-im': ' Dino är en modern XMPP/Jabber-klient med ett tilltalande och avskalat utseende.\n Den stöder OMEMO och OpenPGP för totalsträckskryptering och krypterade ljud-\n och videosamtal mellan två eller flera personer. Den kan passa dig som söker\n ett program som liknar Conversations.', 'tomcat11': ' Apache Tomcat implementerar specifikationerna för Java Servlet och JavaServer Pages (JSP)\n från Oracle och erbjuder en HTTP-webbservermiljö i ”ren Java” för Java-kod.\n .\n Paketet innehåller bara startskript för den systemomfattande demonen. Ingen\n dokumentation eller webbprogram ingår här, installera paketen tomcat11-docs och\n tomcat11-examples om du vill ha dem. Installera tomcat11-user\n istället för det här paketet om du inte vill att Tomcat ska starta som en\n tjänst.', 'yoshimi-data': ' Yoshimi är en mjukvarusyntesizer ursprungligen baserad på ZynAddSubFX2\n .\n Yoshimi upprätthåller kompatibiliteten för ljud och instrument men har nu utökade\n funktioner och tillgänglighet.\n .\n Detta paket ger ljudbanker och förinställningar för Yoshimi.', 'caja-actions': ' Caja-åtgärder är ett tillägg för filhanteraren Caja som gör det möjligt för\n användaren att lägga till ett godtyckligt program som ska startas genom snabbmenyn i\n filhanteraren Caja för valda filer.', 'libvamp-hostsdk3t64': ' Vamp är ett system för insticksprogram för ljudbehandling som extraherar\n beskrivande information ur ljuddata. De kallas vanligen insticksprogram för\n ljudanalys eller för extraktion av ljudegenskaper.\n .\n Detta bibliotek innehåller användbara klasser för att använda Vamp-insticks-\n program från värdprogram skrivna i C++.', 'python3-json5': ' Implementering av läsare och skrivare för JSON5-formatet, med ett gränssnitt\n som liknar Pythons vanliga JSON-gränssnitt för enkel användning.\n .\n Detta paket installerar biblioteket för Python 3.', 'python3-jupyter-events': ' Jupyter Events är ett konfigurerbart händelsesystem som gör det möjligt för\n Jupyters Python-program (t.ex. Jupyter Server, JupyterLab Server,\n JupyterHub, etc.) att sända strukturerade händelsedata som beskriver vad som\n händer i programmet. Annan programvara (t.ex. klientprogram som\n JupyterLab) kan lyssna och svara på dessa händelser.\n .\n Detta paket installerar biblioteket för Python 3.', 'lmms': ' LMMS syftar till att vara ett fritt alternativ till populära men kommersiella\n program med sluten källkod som FruityLoops, Cubase och Logic. Med datorn kan\n du skapa musik genom att göra loopar, syntetisera och mixa ljud, arrangera\n samplingar och spela på ditt MIDI-tangentbord.\n .\n LMMS kombinerar funktionerna i ett tracker-/sequencerprogram för hantering\n av mönster, kanaler, samplingar, låtar och effekter med kraftfulla\n syntar och samplers i ett modernt och lättanvänt grafiskt gränssnitt.', 'gnustep-gui-common': ' GNUstep GUI Library är ett kraftfullt bibliotek med grafiska\n användargränssnittsklasser som är skrivna helt på Objective-C. Klasserna\n baseras på OpenStep-specifikationen och ger användaren ett traditionellt NeXTSTEP-liknande\n utseende och handhavande.\n .\n Detta paket innehåller de gemensamma filer som behövs av GNUstep GUI-biblioteket.'}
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
  (ROOT/'DDTP-nonqt-review-331.json').write_text(json.dumps(evidence,ensure_ascii=False,indent=2)+'\n')
  print('Requeued',len(jobs),'exact revisions for separate local comparison')
 finally:db.close()
if __name__=='__main__':main()
