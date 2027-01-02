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

TEXT={'gir1.2-udisks-2.0': ('GObject-baserat bibliotek för åtkomst till udisks2 – introspektionsdata', 'Preserved GObject and device operations, corrected introspection wording.'), 'gnome-classic': ('Klassisk version av GNOME-skrivbordet', 'Clarified GNOME Shell pronouns and classic session.'), 'r-cran-cellranger': ('GNU R-paket för att mappa cellintervall till rader och kolumner', 'Clarified spreadsheet range notation.'), 'r-cran-isoband': ('Skapa isolinjer och isoband från regelbundna höjdrutnät', 'Restored elevation grids and contour polygon terminology.'), 'xjadeo': ('Videospelare med JACK-synkronisering', 'Clarified JACK synchronization and preserved documentation URL.'), 'csh': ('Skal med C-liknande syntax', 'Corrected shell terminology and historical comparison.'), 'glow': ('Visa Markdown på kommandoraden', 'Clarified Markdown reader and local repository.'), 'libjs-jquery-ui-theme-smoothness': ('Smoothness-tema för jQuery UI', 'Preserved named theme Smoothness.')}
PINNED={'gir1.2-udisks-2.0': ('ed55e7764f683687389549ffe0d94aac14a81f942f42aec1494d6fdb7adc4adb', '02674c09af01c67581cb7e857e61385d11a198d548acffeda54ab7011fb2b1db'), 'gnome-classic': ('1d95c37a84150aac2a8cb70e6ca01dc46b5f26480f5b63e1aa13f38d8b91648c', 'c2dd69d23abb78ade79e7bc4f26e63260064a8f5a15dfb2db8099a5d09c7d3c0'), 'r-cran-cellranger': ('b287ac76197c065df6eddfd5fee2e4fa2700024b4403041012d7a4dd7ffb2f98', '699162b73e6adc88ce9a19351abe6c57c7cf05626959ec36effd4c9dbeb24a1c'), 'r-cran-isoband': ('ba278b09498ae05a6e2fd99d2d08249dcc24ee85cda731d9b91ed7268f403939', '23355162c4486456577d827836903ae5da3ece3a117ce8be309a35ec5e28f396'), 'xjadeo': ('0d01df5a00eb18945413248167d3e6fce5539199bc98b2ad692b5146039ec531', '488aef77e43c7321d269a9d52250f097b94edaf39a7571614c76567e3427cdee'), 'csh': ('d281d75f9906291c8458c4a776617eb5c9f87b7c70d98153a7f3ac2bd3d8e049', '05bb80a32606be41849c4282cad00fcb4c9b029c741139a7531a373838815c8f'), 'glow': ('6570a31256da4b80519c6e406691b5a1af16094d06335c48bc1b285a36e31e42', '8f7eb2a408abb13125abc2eb69a5ea789d0ee59e763cdc9985801e876d8d4747'), 'libjs-jquery-ui-theme-smoothness': ('1daf246e2941fe2a3dd9c0c8c4dec9a07e050ce0cc5701894f189bb5c2ba1898', '1cc37f513d72f064559abdc9f0e160d768c5b667359adb9007033cd8868f4e5d')}
LONGS={'gir1.2-udisks-2.0': ' UDisks-demonen är ett gränssnitt till systemets blockenheter och är\n implementerad via D-Bus. Den hanterar bland annat statusfrågor, montering,\n avmontering, formatering och frånkoppling av lagringsenheter som hårddiskar\n och USB-minnen.\n .\n Paketet tillhandahåller introspektionsdata för libudisks. Det kan användas av\n paket som använder GIRepository-formatet för att generera dynamiska bindningar.', 'gnome-classic': ' Det här paket innehåller de komponenter som krävs för GNOME Classic-sessionen,\n som bygger på GNOME Shell. Sessionen kan startas från en skärmhanterare som GDM och\n kräver 3D-acceleration för att fungera korrekt.\n .\n GNOME Shell tillhandahåller grundläggande gränssnittsfunktioner som att växla\n mellan fönster, starta program eller visa dina aviseringar. Skalet utnyttjar\n kapaciteten hos modern grafikmaskinvara och introducerar innovativa\n gränssnittskoncept för att ge en trevlig och lättanvänd upplevelse. GNOME\n Shell är den centrala tekniken för GNOME-användarupplevelsen.\n .\n GNOME Classic erbjuder en alternativ version av GNOME Shell som använder mer\n traditionella designelement.', 'r-cran-cellranger': ' Detta paket hjälper dig att arbeta med kalkylblad och ange cellintervall i formatet ”A1:D10”.', 'r-cran-isoband': ' En snabb C++-implementering för att generera konturlinjer (isolinjer)\n och konturpolygoner (isoband) från regelbundna rutnät som innehåller\n höjddata.', 'xjadeo': ' Enkel videospelare som tar emot synkronisering från jackd eller MTC. Den kan\n användas för att skapa ljudspår, övervaka video eller andra uppgifter som\n kräver att filmrutor kopplas till ljudhändelser.\n .\n När exempelvis en JACK-klient (som Muse, Rosegarden eller Ardour) fungerar som\n tidsbasmaster visar xjadeo videon synkroniserad med JACK-transporten. xjadeo\n kan läsa MIDI Time Clock som en alternativ synkroniseringskälla.\n .\n xjadeo läser endast medier som stöder sökning som standard. Det rekommenderas starkt att\n installera ett transkodningsverktyg som mencoder eller transcode.\n .\n Dokumentation på nätet: http://xjadeo.sourceforge.net/main.html', 'csh': ' C-skalet skrevs ursprungligen vid UCB för att övervinna begränsningarna i\n Bourne-skalet. Dess flexibilitet och användarvänlighet (vid den tiden) gjorde det\n snabbt till det föredragna skalet tills mer avancerade skal som ksh, bash,\n zsh eller tcsh dök upp. De flesta av de senare innehåller funktioner som\n ursprungligen fanns i csh.\n .\n Det här paket är baserat på aktuella OpenBSD-källor.', 'glow': ' Glow är en terminalbaserad Markdown-läsare som är utformad från grunden för\n att framhäva kommandoradens skönhet och kraft.\n .\n Använd programmet för att hitta Markdown-filer och läsa dokumentation direkt på\n kommandoraden. Glow hittar lokala Markdown-filer i underkataloger eller ett\n lokalt git-arkiv.', 'libjs-jquery-ui-theme-smoothness': ' Detta paket innehåller CSS-stilar och bildfiler.'}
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
  (ROOT/'DDTP-nonqt-review-238.json').write_text(json.dumps(evidence,ensure_ascii=False,indent=2)+'\n')
  print('Requeued',len(jobs),'exact revisions for separate local comparison')
 finally:db.close()
if __name__=='__main__':main()
