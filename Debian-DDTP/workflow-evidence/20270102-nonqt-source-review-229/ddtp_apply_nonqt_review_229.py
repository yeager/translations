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

TEXT={'r-cran-effects': ('Grafisk och tabellformad visning av effekter för glm-modeller i GNU R', 'Corrected generalized and multinomial logit model terminology.'), 'r-cran-survey': ('Analys av komplexa undersökningsurval', 'Clarified survey estimation and weighting methods.'), 'shotcut': ('Videoredigerare', 'Corrected resolution, playback and capture compounds.'), 'shotcut-data': ('Data för videoredigeraren', 'Clarified binary package data files.'), 'r-cran-insight': ('Enkel åtkomst till modellinformation för olika modellobjekt', 'Corrected model access function names and response data wording.'), 'intltool': ('Verktygsskript för internationalisering av XML', 'Clarified translation extraction and merging.'), 'r-cran-formatr': ('Formatera R-kod automatiskt', 'Corrected formatting and Shiny interface wording.'), 'libavif-dev': ('Bibliotek för hantering av .avif-filer (utvecklingsfiler)', 'Clarified portable AV1 Image File Format implementation.')}
PINNED={'r-cran-effects': ('1f6f99d7800ba7e46e400eb705b0ace0d2d19ad939f5ff6646b95e0f183603a8', 'f2b5bd18b1a1dbcfd07063a735b5db65334098ae4edeedc16f494a6cccab1122'), 'r-cran-survey': ('a32e3090e3d721cdd0eb89cc352253fa4e97566853a889d9737a143431cc1162', '195547579ae2f1ae6209edff63e09608aafd50a4b695b9514617051bb600a841'), 'shotcut': ('becbcb3180e415ed678bd93ae5a94e6c8fa859465343b03df2867b400f73a985', '2e69b0e698ccc81588cb71d7659efcc4f670bf44e431edf38875ac0bf7dd1a67'), 'shotcut-data': ('0a1d584fbb008ff9520c2a7c2f06d9e1dc5b2159493c55adf86ac6dd7b61302f', '49369dcaaafaf52f2f8940f7853a5d76b733c43ec12a8e756dca73a869f9d6ea'), 'r-cran-insight': ('dc72123f2db4306c6f65cba9e9ef1209a75f3b11e040cc1a9151c56d28122c9d', '1ba2cf03edf8ac2f72fad01a61407a762567b8e33100781914ab58abed87bfbf'), 'intltool': ('09192297ef6658a8f7ecf8ac1386d8dc1d2d23c4c496aae04fb75f0b8deb88ec', 'bd9aa8647ed611a5d3ba033e61e2b68de8876dc5a5c667a8c3508fc511cdbe20'), 'r-cran-formatr': ('dfe5dbb1a22f115d856bba4de16f02c4d08ce980cc15eeaa128c22850bcfd2ce', 'e0c543692732aef1de7fee7eabeab3d94c4156385334c39a3821b2fb43a4eaac'), 'libavif-dev': ('6c517ddabee745d1d8ec1ef0ee4874a51de668e7be3457621818d1b179fc692d', '1d9fead61936eaa254e212da4e5e0f35d26ca435f6298dfd8c5875b32868d263')}
LONGS={'r-cran-effects': ' Paketet tillhandahåller funktioner för grafisk och tabellformad visning\n av effekter, till exempel interaktioner, för linjära modeller,\n generaliserade linjära modeller, multinomiala logitmodeller och\n logitmodeller med proportionella odds.\n .\n En tidigare version beskrevs i Fox artikel (2003) i Journal of\n Statistical Software, som finns på http://www.jstatsoft.org/v08/i15/', 'r-cran-survey': ' Sammanfattningsstatistik, tvåprovstester, rangtester, generaliserade\n linjära modeller, kumulativa länkmodeller, Coxmodeller, loglinjära\n modeller och allmän skattning med maximal pseudosannolikhet för\n flerstegsstratifierade, klusterbaserade och ojämnt viktade\n undersökningsurval. Varianser beräknas genom Taylorserielinjärisering\n eller replikatvikter. Efterstratifiering, kalibrering och raking.\n Tvåfas- och flerfasdesign för delurval. Grafik. PPS-urval utan\n återläggning. Skattning för små områden. Urvalsdesigner med dubbla ramar.', 'shotcut': ' Detta är en videoredigerare med funktioner som stöd för 4K-upplösning,\n uppspelning av nätverksströmmar och inspelning av ljud och video från\n webbkamera, samt mycket mer.', 'shotcut-data': ' Detta är en videoredigerare med funktioner som stöd för 4K-upplösning,\n uppspelning av nätverksströmmar och inspelning av ljud och video från\n webbkamera, samt mycket mer.\n .\n Dessa datafiler behövs för binärpaketet.', 'r-cran-insight': " Ett verktyg som ger enkel, intuitiv och konsekvent åtkomst till\n information i olika R-modeller, till exempel modellformler,\n modelltermer, information om slumpmässiga effekter, data som använts\n för att anpassa modellen eller data från svarsvariabler. Paketet\n insight kretsar främst kring två typer av funktioner. Funktioner som\n hittar information eller dess namn börjar med 'find_', och funktioner\n som hämtar underliggande data börjar med 'get_'. Paketet har en\n enhetlig syntax och fungerar med många olika modellobjekt som annars\n saknar funktioner för åtkomst till denna information.", 'intltool': ' Extraherar automatiskt översättningsbara strängar från oaf-, glade-,\n bonobo ui-, nautilus theme- och andra XML-filer till po-filer.\n .\n Sammanfogar automatiskt översättningar från po-filer tillbaka till\n .oaf-filer med 7-bitarsren kodning. Sammanfogningsmekanismen kan också\n utökas för att stödja andra typer av XML-filer.', 'r-cran-formatr': ' GNU R-paketet formatr tillhandahåller funktionen tidy_source() för att\n formatera R-källkod. Blanksteg och indrag läggs till automatiskt, och\n kommentarer bevaras under vissa förutsättningar, så att koden blir mer\n lättläst och prydlig. Paketet innehåller också en Shiny-app som\n användargränssnitt, se tidy_app().', 'libavif-dev': ' Biblioteket syftar till att vara en lättanvänd, portabel\n C-implementation av AV1 Image File Format enligt beskrivningen på\n https://aomediacodec.github.io/av1-avif/.\n .\n Detta paket innehåller utvecklingsfilerna.'}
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
  (ROOT/'DDTP-nonqt-review-229.json').write_text(json.dumps(evidence,ensure_ascii=False,indent=2)+'\n')
  print('Requeued',len(jobs),'exact revisions for separate local comparison')
 finally:db.close()
if __name__=='__main__':main()
