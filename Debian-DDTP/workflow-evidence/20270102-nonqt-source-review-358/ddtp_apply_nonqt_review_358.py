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

TEXT={'libhidapi-dev': ('Plattformsoberoende HID-bibliotek (utvecklingsfiler)', 'Compared full signed source and corrected Swedish terminology and grammar.'), 'libplack-middleware-fixmissingbodyinredirect-perl': ('Plack::Middleware som ser till att omdirigeringssvar har en svarskropp', 'Compared full signed source and corrected Swedish terminology and grammar.'), 'libsope1': ('SKYRiX Object Publishing Environment (delade bibliotek)', 'Compared full signed source and corrected Swedish terminology and grammar.'), 'libjnr-unixsocket-java': ('Java-åtkomst till inbyggda bibliotek för Unix-socklar', 'Compared full signed source and corrected Swedish terminology and grammar.'), 'plasma-mobile': ('Användargränssnitt för telefoner baserat på Plasma', 'Compared full signed source and corrected Swedish terminology and grammar.'), 'libopenaptx0': ('Kodek för ljudbehandling (aptX), delade bibliotek', 'Compared full signed source and corrected Swedish terminology and grammar.'), 'shiboken6': ('Generator för CPython-bindningar till C++-bibliotek', 'Compared full signed source and corrected Swedish terminology and grammar.'), 'libvamp-sdk2t64': ('Hjälpbibliotek i C++ för Vamp-insticksprogram', 'Compared full signed source and corrected Swedish terminology and grammar.'), 'guitarix-common': ('Guitarix – gemensamma filer', 'Compared full signed source and corrected Swedish terminology and grammar.'), 'ibus-unikey': ('Vietnamesisk inmatningsmotor för IBus med Unikey', 'Compared full signed source and corrected Swedish terminology and grammar.'), 'libapogee3t64': ('Apogee-bibliotek för kamerastyrning', 'Compared full signed source and corrected Swedish terminology and grammar.'), 'libmpd1': ('Klientbibliotek på hög nivå för Music Player Daemon', 'Compared full signed source and corrected Swedish terminology and grammar.')}
PINNED={'libhidapi-dev': ('7245837ee867956efc6341feabd4a17649a0221f0852a943d500c97a6f35a47e', 'b000578488e078367946830e25dea6e5157916bea3520876aab86e7f5b9e0a29'), 'libplack-middleware-fixmissingbodyinredirect-perl': ('37d6cdafd0763bfba3c565444fdc35e491c614b47d1229ee1e9f9f890cf67e7a', '56222fecc8ee773d4ea9363e46bab6756b0c4c86f3ce8755141b615be8c001b3'), 'libsope1': ('f5d29f5b7eda51b033a884d70fa75a1a944809e5a491b2f5d58114744690b4dd', '855be916cb35d38f901a0c509e8bb01bcab7a11a8d59973d8a88187a599bf1f2'), 'libjnr-unixsocket-java': ('0fb207b161cddd0b3be588f3beb97c3353247adeb6b5072aab72ea5f51c32e9a', 'decaa253386542d489aa813573c8c18c3a4f695b674fa86d4adf73922e812362'), 'plasma-mobile': ('6e9bbb799b6b848d531349fc2d789b9e7a764717467e6cdb16dba120d9036a37', 'f99b6cf4be003b0a265fd7433ff0651a602353013173dc6a539b986bbca9ad73'), 'libopenaptx0': ('aced59331954f6cfee8dd6a27529b794cc6208dcc8a18e3f01dec2ccc1a31b6f', '9dbca3ea7b8c60ac959e543b798b255f335626e43b237f98b68289ceccc72140'), 'shiboken6': ('4c39c63197136451812ac931e6c69cc53a5515667d11ca1cc91fa3ba5f652366', 'cfcb34d1e031325fc742849ccc6dfd2436974e16240f18571d47157815f5bff8'), 'libvamp-sdk2t64': ('f40ac8dde267a906f14465cd4d74086f3537c0ba0ba6e42aea3383a669794187', '9a215d7eecfbba865566e136b96f714a3b1ebbb42a115309580dfb187e6d2995'), 'guitarix-common': ('04ced9346dc90bb41e6dc94ad4ecc7f290889a401dec0b8dda6e0c20f18d7c4e', 'fd2d92cea738d1342c88a17c49f79ef7d40eec735d4126380653272f029ed0d0'), 'ibus-unikey': ('f4ee842c295bd9068195a93f291e844f539f6051b700dc789d98cfcce4d2542d', 'e5082d5808738a80ebb2654815e59de4519ba2b6a3c94e67d229ebec9a793b6e'), 'libapogee3t64': ('e5c8a7233db089534dddbca9d250e408f355517e6926a1360494fdf1b28ec923', '67a8932a0a830546e752747fe555d033d800e109e5704973530382a96c1e361e'), 'libmpd1': ('c0b73735e84e0cbd6736e9ad8ba23fd526c70915cec47c22e85ad18ef6822bfb', 'd4e93072b20ace1c3291b286c16d1128d071d31daf9103d371931c194d492680')}
LONGS={'libhidapi-dev': ' HIDAPI är ett plattformsoberoende bibliotek som gör det enkelt för program att\n kommunicera med Bluetooth- och USB-enheter av HID-klass.\n .\n Detta paket innehåller filerna som behövs för att kompilera och länka program\n som använder HIDAPI.', 'libplack-middleware-fixmissingbodyinredirect-perl': ' Plack::Middleware::FixMissingBodyInRedirect anger en minimal svarskropp för\n omdirigeringssvar när ingen redan har angetts. Det kan vara användbart när en\n användare har stängt av automatisk omdirigering.', 'libsope1': ' En omfattande uppsättning Objective-C-ramverk som tillsammans bildar en\n komplett miljö för webbprogramservrar. Förutom en programserver som är\n kompatibel med Apple WebObjects och har utökats med Zope-koncept innehåller\n den ett stort antal återanvändbara klasser för XML-bearbetning (SAX, DOM),\n MIME/IMAP4, LDAP-anslutningar, RDBMS-anslutningar och tolkning av iCalendar.\n .\n Detta paket innehåller de delade biblioteken.', 'libjnr-unixsocket-java': ' Java Native Runtime (JNR) är en samling Java-bibliotek som gör det enklare att\n använda funktioner på operativsystemsnivå. JNR använder en annan metod än JNI\n eller JNA för att förenkla programmeringen med bibehållen prestanda.\n .\n Paketet jnr-unixsocket ger Java åtkomst till Unix-domänsocklarnas versioner av\n socket(), listen(), bind(), accept(), connect() och andra funktioner via\n operativsystemets inbyggda bibliotek.', 'plasma-mobile': ' Plasma Mobile är ett grafiskt användargränssnitt med ett ekosystem inriktat på\n mobila enheter, byggt på KDE Plasmas programvarustapel.\n .\n Projektet har en pragmatisk och inkluderande hållning till program oavsett\n verktygslåda, så att användarna själva kan välja vilka program de vill använda\n på sin enhet.\n .\n Plasma Mobile strävar efter att bidra till och implementera öppna standarder.\n Utvecklingen sker öppet och vem som helst kan delta.', 'libopenaptx0': ' Stöd för kodekvarianterna aptX och aptX HD. Båda arbetar med råa, signerade\n 24-bitars stereoljudsampel med en fast kompressionskvot på 6:1 för aptX och\n 4:1 för aptX HD.\n .\n Detta paket innehåller de delade biblioteken.', 'shiboken6': ' Shiboken6 genererar bindningar till C++-bibliotek genom att skapa\n CPython-källkod. Det samlar in information från bibliotekens huvudfiler och\n sammanfogar den sedan med ändringar och handskriven kod som anges i\n typsystemsbeskrivningen.\n .\n Shiboken6 används för att skapa bindningarna till PySide6.', 'libvamp-sdk2t64': ' Vamp är ett system för insticksprogram för ljudbehandling som extraherar\n beskrivande information ur ljuddata. De kallas vanligen insticksprogram för\n ljudanalys eller extraktion av ljudegenskaper.\n .\n Om du vill utveckla Vamp-insticksprogram i C++ bör du använda detta bibliotek\n för att exponera det officiella C-API:et för värdprogram.', 'guitarix-common': ' Guitarix är en rockgitarrförstärkare för JACK Audio Connection Kit med en\n ingång och två utgångar. Det är utformat för att ge bra gitarrljud för thrash,\n metal, rock och blues.\n .\n Guitarix finns med ett GTK+-gränssnitt och projektet tillhandahåller LV2- och\n LADSPA-insticksprogram (se paketen guitarix-lv2 och guitarix-ladspa).\n .\n Detta paket innehåller Guitarix arkitekturoberoende filer, till exempel\n konfigurationsfiler, bilder och ljud.', 'ibus-unikey': ' IBus står för Intelligent Input Bus och är ett nytt ramverk för inmatning i\n Linux. Det tillhandahåller ett funktionsrikt och användarvänligt gränssnitt\n för inmatningsmetoder. Det kan också hjälpa utvecklare att enkelt skapa\n inmatningsmetoder.\n .\n Ibus-Unikey är en vietnamesisk inmatningsmetod för IBus. Det använder\n Unikey-motorn för att bearbeta tangenttryckningshändelser.', 'libapogee3t64': ' Detta paket innehåller fristående versioner av Apogees enhetsdrivrutiner för\n Linux. De är främst avsedda för utvecklare som vill lägga till stöd för att\n styra Apogee-kameror i sina program. De kan också användas för att styra\n Apogee CCD-enheter och filterhjul.\n .\n Detta paket innehåller biblioteket.', 'libmpd1': ' LibMpd är ett bibliotek som tillhandahåller ett återanropsbaserat gränssnitt\n på hög nivå för åtkomst till Music Player Daemon (mpd).\n .\n Detta paket innehåller de delade biblioteken.'}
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
  (ROOT/'DDTP-nonqt-review-358.json').write_text(json.dumps(evidence,ensure_ascii=False,indent=2)+'\n')
  print('Requeued',len(jobs),'exact revisions for separate local comparison')
 finally:db.close()
if __name__=='__main__':main()
