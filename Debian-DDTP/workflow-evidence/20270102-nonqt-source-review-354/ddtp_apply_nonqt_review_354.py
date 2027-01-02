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

TEXT={'glusterfs-cli': ('Klustrat filsystem – kommandoradsverktyg', 'Compared full signed source and corrected Swedish terminology and grammar.'), 'nvidia-xconfig': ('Utfasat X-konfigurationsverktyg för ofria drivrutiner från NVIDIA', 'Compared full signed source and corrected Swedish terminology and grammar.'), 'indi-dsi': ('INDI-drivrutin för Meade DSI Pro I/II/III', 'Compared full signed source and corrected Swedish terminology and grammar.'), 'openrazer-daemon': ('OpenRazer-drivrutiner för kringutrustning (demon)', 'Compared full signed source and corrected Swedish terminology and grammar.'), 'node-isaacs-nonrecursive-glob-match': ('Globmatchning av en sökvägsdel utan rekursion eller ReDoS', 'Compared full signed source and corrected Swedish terminology and grammar.'), 'gerbera': ('Gerbera UPnP-medieserver', 'Compared full signed source and corrected Swedish terminology and grammar.'), 'caja-share': ('Dela snabbt en mapp från filhanteraren Caja', 'Compared full signed source and corrected Swedish terminology and grammar.'), 'kdevelop': ('Integrerad utvecklingsmiljö för C/C++ och andra språk', 'Compared full signed source and corrected Swedish terminology and grammar.')}
PINNED={'glusterfs-cli': ('5c1bfe6819f7a0771b6d8416960ac976222e7d3b435013f281b6a15a354c2700', '89cf6cf71211766421232487811e164068d3c235c29063f5ec28022efacd5c53'), 'nvidia-xconfig': ('7104a6bf542495d9610ca512ec5551dced26bae8c31d33f1cc1cd512864ecbed', 'fcaa33b6016a68d282763f9713650f289b7c11e04463eac381d5bba380f3eee2'), 'indi-dsi': ('07941f66868ac5faa7bf876a94b9c08552e708e9a1b228bc74b81694368fb423', '35d48a8c4aaea6c58e786ff29a39e459a47254c1a607be901a2c9cdde73265b1'), 'openrazer-daemon': ('833504fde6231d881d90c329602af70ae2cd5c98d07348924870b2a3b0b03920', 'cbca77bd55e767d2059e7046628f1c36472032dfece1f8914f8d1ebba8f2a7f0'), 'node-isaacs-nonrecursive-glob-match': ('a9f81d882efe2aef9e4b51a95c4d5203e152b16bffaf73ce6324a56c5eb8a4d6', '5406e9f54056f2da5217ddd435fe370265ffed88dd4d701cd150fb8cfb915eb9'), 'gerbera': ('42d64e0586d3146065ca666d1d123e80ebbdc3229ee4c538558119351b321a48', '8db743ea7133328fb9d0eebf51c7eb9d768af62f6f3969e200d555f09eb86936'), 'caja-share': ('8035b7b58fd7e7cd7f166ebd9c5366060230ae224feb94d6243f90698b666a6c', '7cba32aaa61499acd68385904d07fac594901efaf69690291acc4eed89cec696'), 'kdevelop': ('ba7cc5250e93c878ba7cfb67a6fe821d12a76a21fe65226e09ab224525828397', '57c09fb8e320cdb761033c46e54e4bddf8792d37fbb918113fa312f0b276b8f6')}
LONGS={'glusterfs-cli': ' GlusterFS är ett klustrat filsystem som kan skalas till flera petabyte. Det\n sammanför olika lagringsenheter via InfiniBand RDMA eller TCP/IP till ett\n stort parallellt nätverksfilsystem. GlusterFS har ett omfattande funktions-\n och tilläggsstöd. Det lånar ett kraftfullt koncept som kallas Translators från\n GNU Hurd-kärnan. Stora delar av koden i GlusterFS körs i användarutrymmet och\n är enkla att hantera.\n .\n Detta paket tillhandahåller kommandoradsverktyget gluster.', 'nvidia-xconfig': ' Detta verktyg är utfasat. drivrutiner från NVIDIA integreras nu automatiskt\n med Xorg-serverns konfiguration. För vanliga inställningar behövs inte längre\n någon xorg.conf.\n .\n Programmet nvidia-xconfig hjälper till att hantera X-konfigurationsfiler,\n främst på system som använder ofria drivrutiner från NVIDIA. Det ändrar\n automatiskt konfigurationen så att NVIDIA-drivrutinen används och kan lägga\n till ytterligare alternativ som anges på kommandoraden.', 'indi-dsi': ' Detta paket innehåller en INDI-drivrutin för kamerorna Meade DSI Pro I/II/III.\n .\n Drivrutinen är kompatibel med alla INDI-klienter, till exempel KStars och\n Xephem.', 'openrazer-daemon': ' OpenRazer är en samling GNU/Linux-drivrutiner för Razer-enheter. Bland de\n enheter som stöds finns tangentbord, möss, musmattor, headset och diverse\n annan utrustning.\n .\n Detta paket tillhandahåller en demon i användarutrymmet som kommunicerar med\n drivrutinen. Det innehåller en systemd-användarenhet och en AppStream-fil.', 'node-isaacs-nonrecursive-glob-match': ' Modulen tillhandahåller en Matcher-klass för att matcha en enda sökvägsdel, en\n sträng utan snedstreck, på polynomisk tid. Till skillnad från globmatchare som\n bygger på reguljära uttryck gör den ingen rekursiv bakåtspårning. Därför kan\n mönster som "a*a*a*a*a*a*a" inte användas för överbelastningsattacker.\n .\n Node.js är en händelsebaserad JavaScript-motor på serversidan.', 'gerbera': ' Gerbera är en UPnP-medieserver med ett trevligt webbgränssnitt som bygger på\n MediaTomb. Det gör att du kan strömma digitala medier genom hemnätverket och\n lyssna på eller titta på dem på olika UPnP-kompatibla enheter.\n .\n Gerbera implementerar specifikationen UPnP MediaServer V 1.0 som finns på\n http://www.upnp.org/. Den nuvarande implementationen fokuserar på de delar som\n krävs enligt specifikationen, men Gerberas funktioner täcker även de valfria\n delarna.', 'caja-share': ' Caja är den officiella filhanteraren för skrivbordsmiljön MATE. Detta paket\n lägger till fler funktioner i Caja.\n .\n Tillägget Caja Share gör att du snabbt kan dela en mapp från filhanteraren\n Caja utan root-åtkomst. Det använder Samba, så att mapparna kan nås från alla\n operativsystem.', 'kdevelop': ' KDevelop är en fri integrerad utvecklingsmiljö (IDE) med öppen källkod. Den\n erbjuder funktioner för redigering, navigering och felsökning för flera\n programmeringsspråk samt integration med flera byggsystem och\n versionshanteringssystem genom en insticksbaserad arkitektur.\n .\n KDevelop har bakändar för parsning av C, C++ och JavaScript/QML och\n ytterligare externa insticksprogram för bland annat PHP och Python.'}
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
  (ROOT/'DDTP-nonqt-review-354.json').write_text(json.dumps(evidence,ensure_ascii=False,indent=2)+'\n')
  print('Requeued',len(jobs),'exact revisions for separate local comparison')
 finally:db.close()
if __name__=='__main__':main()
