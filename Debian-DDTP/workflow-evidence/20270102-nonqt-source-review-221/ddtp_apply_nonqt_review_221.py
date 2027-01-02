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

TEXT={'r-cran-colorspace': ('Verktygslåda för att hantera och bedöma färger och paletter', 'Corrected color manipulation and palette assessment terminology.'), 'shtool': ('Portabelt skalverktyg från GNU-projektet', 'Clarified shell script aggregation and build tasks.'), 'python3-rlpycairo': ('Insticksprogram för ReportLab PDF Toolkit', 'Corrected rendering backend and text path terminology.'), 'libktorrent-l10n': ('Lokaliseringsfiler för KTorrent-biblioteket', 'Corrected product names and protocol spelling.')}
PINNED={'r-cran-colorspace': ('686b0242d77e52406aed3411f768dbe15650015c7d6bb0aa8783cbbce208fb4e', 'cb8b4ef018f5403630d5d8bcefa7bfd57feda7d14189bcf57a7f4d37346aa7c9'), 'shtool': ('9bd6d4fe467bf2da0e96a24469cb4c02faa2a63a2f5613666428746d5ff75f99', '577ec8fd0a14a90488b55693233e82ff520fa125eef4baf264439fd2fda80c4f'), 'python3-rlpycairo': ('01fac1025908e99806197a6dedb6c9ac50fa452c01898152d6bbdaa580b66b9a', 'd27a2b0342df98ac772fa7a64931c6285e5b49a0f6e3662dfa3d837fe8df0564'), 'libktorrent-l10n': ('deabb918b3be5fe8e832a74a5cc9aeac686991d5cdbd1efdaa8a83aca4737b8c', '6884dfe6df5a0a753655bf69d725a76d861a4773177d37971ca7b0c23d2b0ff9')}
LONGS={'r-cran-colorspace': ' Gör omvandlingar mellan olika färgrymder, däribland RGB, HSV, HLS,\n CIEXYZ, CIELUV, HCL (polär CIELUV), CIELAB och polär CIELAB.\n Kvalitativa, sekventiella och divergerande färgpaletter baserade på\n HCL-färger tillhandahålls tillsammans med motsvarande\n ggplot2-färgskalor. Valet av färgpalett underlättas av en interaktiv\n app med antingen ett Tcl/Tk- eller ett shiny-gränssnitt och av\n shiny-appar med en HCL-färgväljare och en simulator för nedsatt\n färgseende. Funktionerna för att rita och bedöma paletter omfattar\n färgrutor, visualiseringar av HCL-rummet och banor i HCL- och/eller\n RGB-spektrumet. Funktioner för färgmanipulering omfattar minskad\n mättnad, ljusare och mörkare färger, blandning och simulering av\n nedsatt färgseende (deuteranomali, protanomali, tritanomali).\n Detaljer finns på projektets webbplats\n <https://colorspace.R-Forge.R-project.org/> och i den tillhörande\n vetenskapliga artikeln, Zeileis med flera (2020, Journal of Statistical\n Software, <doi:10.18637/jss.v096.i01>).', 'shtool': ' GNU shtool är ett verktyg för programvaruutvecklare. Det sammanför små\n men mycket stabila och portabla skalskript till ett enda skalverktyg.\n Alla ingående skript har använts framgångsrikt under många år i olika\n fria programvaruprojekt.\n .\n Det sammanställda shtool-programmet är avsett att användas i\n källkodsträdet för andra fria programvarupaket. Där kan det ta över\n olika, vanligtvis icke-portabla uppgifter som rör byggandet och\n installationen av ett sådant paket. Det kan särskilt ersätta de gamla\n skripten mkdir.sh, install.sh och liknande.\n .\n GNU shtool innehåller för närvarande följande verktyg: echo, mdate,\n table, prop, move, install, mkdir, mkln, mkshadow, fixperm, rotate,\n tarball, subst, platform, arx, slo, scpp, version och path.', 'python3-rlpycairo': " Detta är ett insticksprogram för ReportLab PDF Toolkit, som skapar\n avancerade PDF-dokument och diagram i olika raster- och\n vektorformat.\n .\n Insticksprogrammet är avsett att ersätta det mesta av användningen av\n det libart-baserade C-tillägget _renderPM, som har visat sig ha problem\n vid rendering av komplexa dokument.\n .\n Denna bakände kan aktiveras genom att ställa in\n reportlab.rl_config.renderPMBackend = 'rlPyCairo'. Alla metoder som\n beskrivs i reportlab/rl_config.py kan användas för detta.\n .\n Den nya bakänden verkar kunna hantera samma funktioner som _renderPM.\n Den verkar bara vara sämre vid rendering av skalade bilder och i fråga\n om hastigheten vid textritning.\n .\n För närvarande använder rlPyCairo-bakänden bara tillägget _renderPM\n för att använda dess mappning av ReportLabs teckensnittsnamn och\n extrahera sökvägar för rendering. Det är utan tvekan orsaken till att\n textrenderingen är långsam.", 'libktorrent-l10n': ' KTorrent-biblioteket är en implementation av BitTorrent-protokollet\n baserad på C++, Qt och KDE Frameworks, främst för klientsidan.\n .\n Paketet innehåller översättningar av KTorrent-biblioteket.'}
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
  (ROOT/'DDTP-nonqt-review-221.json').write_text(json.dumps(evidence,ensure_ascii=False,indent=2)+'\n')
  print('Requeued',len(jobs),'exact revisions for separate local comparison')
 finally:db.close()
if __name__=='__main__':main()
