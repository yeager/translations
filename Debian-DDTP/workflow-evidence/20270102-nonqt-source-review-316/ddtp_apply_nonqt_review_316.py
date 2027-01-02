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

TEXT={'supertuxkart-data': ('3D-arkadracerspel med förare, banor och spellägen (data)', 'Clarify racing and game mode terminology.'), 'lsp-plugins-ladspa': ('Ljudinsticksprogram från LSP (Linux Studio Plugins) för LADSPA', 'Correct Swedish audio plugin compounds.'), 'xdg-desktop-portal-hyprland': ('XDG Desktop Portal-bakände för Hyprland', 'Clarify the portal backend and compositor references.'), 'lxqt-about': ('Om-dialogruta för LXQt', 'Use natural Swedish phrasing for the About screen.'), 'libipc-sharelite-perl': ('Perl-modul som tillhandahåller ett enkelt gränssnitt till delat minne', 'Correct the final Swedish definite form.')}
PINNED={'supertuxkart-data': ('4aa96405cb4c7bad929bce26a7a59f6c90f31179e9c93f12147aba814b76b082', 'ca1669db157c13d82d9d3b3a567c5f51d58ab633f5ed423024bb9009e99afa0c'), 'lsp-plugins-ladspa': ('0a20685e21b5d9afde64491ba0b460720cd6dbc833ba9bf08a5be8108baf0424', 'b06e2a254d28957e2dbc07283815bcf73875fad6be54a8992684da3de1b60be8'), 'xdg-desktop-portal-hyprland': ('537faa0878b1e37be9802e2e683b6dad9a2a738f765fdbe81097ea1921072b9b', 'fc143539005e364e50025ec373d656bf3a40c0dd41b115770480cf82416480a8'), 'lxqt-about': ('adcfe9dd1ff4901786d848c3036ead77d96c5f4a328f3c2b6cd5270afab98cf9', 'ec41d86f618de5bc16e8024e040817bd0293ffe9680b22399c2310eeb72e14fd'), 'libipc-sharelite-perl': ('ed0c9bb2f1b044b4d333086f16b37a5f407a155907aab2869fe9670fb67dbf53', '1c02a6be521c401a9d6eff8c41e0acd830cbceaac2d5b98086f927da385b27f6')}
LONGS={'supertuxkart-data': ' Kart. Nitro. Action! SuperTuxKart är ett 3D-arkadracerspel med öppen källkod som\n erbjuder en mängd olika karaktärer, banor och spellägen. Målet är att skapa\n ett spel som är roligare än realistiskt och som erbjuder en underhållande\n upplevelse för alla åldrar.\n .\n Upptäck mysteriet med en undervattensvärld, eller kör genom djungeln i Val\n Verde och besök det berömda Cocoa Temple. Tävla under jord eller i ett\n rymdskepp, genom lantliga jordbruksmarker eller på en främmande planet. Eller\n vila under palmerna på stranden och se på när de andra kartarna kör om dig.\n Men ät inte bananerna! Se upp för bowlingklot, sugproppar, tuggummi och kakor\n som dina motståndare kastar.\n .\n Du kan köra ett enskilt lopp mot andra kartar, tävla i ett av flera Grand\n Prix, försöka slå högsta poäng i tidskval på egen hand, spela i stridsläge mot\n datorn eller dina vänner och mycket mer! För en större utmaning kan du tävla\n online mot spelare från hela världen och visa dina färdigheter på racerbanan!\n .\n Detta paket innehåller datafiler för SuperTuxKart.', 'lsp-plugins-ladspa': ' Linux Studio Plugins (LSP) tillhandahåller en samling ljudeffekter, syntar och\n ett urval ljudverktyg för musik- och ljudproduktion. Det tillhandahåller\n fristående JACK-klienter och kan integreras i insticksramverken LV2, CLAP,\n LADSPA, VST3 och VST2.\n .\n LSP tillhandahåller följande insticksmoduler:\n .\n Ljudeffekter: begränsare, dynamikprocessorer, expandrar, grindar, grafiska equalizerfilter, impulssvar, impulsreverb, kompressorer, flerbandskompressorer,\n parametriska equalizerfilter, fasdetektor, sidokedjestyrda flerbandskompressorer,\n sidokedjestyrda begränsare, sidokedjestyrda dynamikprocessorer,\n sidokedjestyrda expandrar, sidokedjestyrda grindar, sidokedjestyrda\n kompressorer, slapback-fördröjningar, fördröjningskompensatorer, utlösare.\n .\n Synthar: samplare och multisamplare.\n .\n Verktyg: latensmätare, oscillatorer, profilerare, spektrumanalysatorer och\n MIDI-utlösare.\n .\n Detta paket tillhandahåller insticksprogram för LADSPA.', 'xdg-desktop-portal-hyprland': ' Detta paket tillhandahåller en bakände för XDG Desktop Portal för Hyprland. Det är\n ett program som låter andra applikationer kommunicera snabbt med kompositorn\n via D-Bus.\n .\n Du behöver inte använda xdg-desktop-portal-hyprland. Hyprland fungerar med\n xdg-desktop-portal-wlr, men xdg-desktop-portal-hyprland har fler funktioner,\n till exempel fönsterdelning.\n .\n Å andra sidan kommer xdg-desktop-portal-hyprland att fungera på andra\n wlroots-baserade kompositörer, även om det är begränsat till\n xdg-desktop-portal-wlr-funktionerna (andra kommer att inaktiveras).', 'lxqt-about': ' Om-dialogrutan för LXQt\n .\n Paketet innehåller LXQt:s Om-dialogruta.', 'libipc-sharelite-perl': ' IPC::ShareLite tillhandahåller ett enkelt gränssnitt till delat minne, vilket\n möjliggör effektiv dataöverföring mellan processer. Ditt operativsystem måste\n stödja SysV IPC (delat minne och semaforer) för att du ska kunna använda den\n här modulen.'}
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
  (ROOT/'DDTP-nonqt-review-316.json').write_text(json.dumps(evidence,ensure_ascii=False,indent=2)+'\n')
  print('Requeued',len(jobs),'exact revisions for separate local comparison')
 finally:db.close()
if __name__=='__main__':main()
