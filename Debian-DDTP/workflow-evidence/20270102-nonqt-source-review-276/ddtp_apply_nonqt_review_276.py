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

TEXT={'libhash-ordered-perl': ('Implementering av en ordnad hashklass i Perl', 'Clarified ordered hash implementation.'), 'libhx43t64': ('C-bibliotek för köer, träd, IO och hjälpfunktioner', 'Corrected data structure terminology.'), 'node-type-detect': ('Förbättrad typidentifiering för Node.js och webbläsaren', 'Corrected type detection and browser normalization.'), 'liblog4cplus9': ('Loggnings-API för C++ efter förebild av Java-API:t log4j – delat bibliotek', 'Clarified logging granularity and API.'), 'libtext-unaccent-perl': ('Funktioner för att ta bort accenter med UTF16 som mellanformat', 'Corrected module grammar and encoding.'), 'python3-distutils-extra': ('Tillägg till Pythons byggsystem distutils', 'Clarified automatic build conventions.'), 'libtest-warn-perl': ('Testmodul för att kontrollera vilka varningar som genereras', 'Checked warning test terminology.'), 'libvips-tools': ('Bildbehandlingssystem för mycket stora bilder – verktyg', 'Corrected large image and mosaic wording.')}
PINNED={'libhash-ordered-perl': ('1e9706df959aafdff76366219cdbe42ac3a9149725708de72646fe9be99e081b', 'c1beedb69bdffd29805e0d2ce192ad918f4bc4d96430982fe10198d818e309bd'), 'libhx43t64': ('984d4b0ee83a2f17b466a472f4aad1d046be6db5eb079976fdd2b709e8d1dc8c', '6431072fcee5ee0d86623aeb4ccfc1dc152d9d78c92f5b1e0437c199eb29ce36'), 'node-type-detect': ('5b66a38672993b3bd5bb216929df3810dbbbda7237ac09e8ac09d3cbcf896a8f', 'b7c647b762e56a50e47cdd85e1dc0a1ba1f42b8a14d77373d17371ce13c95b25'), 'liblog4cplus9': ('752a05e53336f52e980b4fe9834a7e62dcec0356c3972a8ee0622ffb326c9394', '8a484128720663cca506ca0fe7dfc0a7c971461561726a993735876ef3718a81'), 'libtext-unaccent-perl': ('e24e03c068207df40d59fa1d36202dc2d3ead6a9cc6fca45acc5cf203ed37547', '94ff83ba28879bdbb495ebd9ffbed9b0fb0598aacad7f2d95ad617dc75a56b0a'), 'python3-distutils-extra': ('6a58c4617f8a643dae018aea5274dbbbaeb96f61606db53365baeea8d37ffe7b', '511701bf01787c2266a4362a99fceb19caae9574d1b6723aff7f101a36a08ca0'), 'libtest-warn-perl': ('d4ee995f95b18f44716320663a96489eb3cf80afb0d40ea48dccb671d19d7f03', '13be618c6bbea4dc1ebd3b3c20ee39f089e7307351b8653a9f77211a93928fe7'), 'libvips-tools': ('4fa10cba26cff28f0d2f2be698921b1b6ec36aa1b87a232a64acd1f228962456', '0656f60eaadd3fd29de6e07cecfd78e6c1b09a1f59a873968dc78c9b04c8f405')}
LONGS={'libhash-ordered-perl': ' Hash::Ordered implementerar en ordnad hash som kopplar nycklar till värden\n som en Perl-hash men behåller nycklarna i en konsekvent ordning. Eftersom\n den implementeras som ett objekt och hanteras med metodanrop är den mycket\n långsammare än en Perl-hash. Det är kostnaden för att behålla ordningen.\n .\n Jämfört med andra ordnade hashimplementationer är Hash::Ordered dock\n optimerad för att hämta och ställa in enskilda element och är i allmänhet\n snabbare även för de flesta andra uppgifter. Se Hash::Ordered::Benchmarks\n för detaljer.', 'libhx43t64': ' Ett C-bibliotek (med vissa C++-bindningar tillgängliga) som tillhandahåller\n vanliga datastrukturer och funktioner, såsom avbildningar, dubbelsidiga\n köer, länkade listor, strängformatering och automatisk storleksanpassning,\n tolkning av alternativ och konfigurationsfiler samt typkontrollerade\n typomvandlingar.\n .\n Detta paket innehåller de delade biblioteken.', 'node-type-detect': ' Type Detect är en modul för att identifiera typen för ett givet objekt.\n Den returnerar en strängrepresentation av objektets typ, antingen med\n typeof eller @@toStringTag.\n .\n Den normaliserar också vissa objektnamn för att de ska vara enhetliga\n mellan webbläsare.\n .\n Node.js är en händelsebaserad JavaScript-motor på serversidan.', 'liblog4cplus9': ' log4cplus är ett lättanvänt loggnings-API för C++ som ger trådsäker,\n flexibel kontroll över logghantering och konfiguration med valfri\n detaljnivå. Det är utformat efter Java-API:t log4j.', 'libtext-unaccent-perl': ' Text::Unaccent är en modul som tillhandahåller funktioner för att ta bort\n accenter från en sträng. Strängen été blir exempelvis ete.\n Teckenuppsättningen för indatasträngen anges som ett argument. Indata\n konverteras till UTF-16 med iconv(3), accenterna tas bort och resultatet\n konverteras tillbaka till den ursprungliga teckenuppsättningen. Kommandot\n iconv -l på GNU/Linux visar alla teckenuppsättningar som stöds.', 'python3-distutils-extra': ' Detta paket tillhandahåller ytterligare funktioner för Pythons distutils och\n setuptools. Det gör det enkelt att integrera gettext, ikoner och\n GNOME-dokumentation i bygg- och installationsprocessen.\n .\n Det tillhandahåller också en ”auto”-modul med ett automatiskt byggsystem\n som gör det man menar. Om du följer konventionerna behöver du inte skriva\n setup.cfg, POTFILES.in eller MANIFEST.in. setup.py behöver bara innehålla\n paketets metadata, såsom projektnamn och version.', 'libtest-warn-perl': ' Test::Warn erbjuder ett enkelt sätt att testa vilka varningar som genereras\n i viss Perl-kod. Det är kompatibelt med Test::More-familjen av verktyg\n och liknar Test::Exception.', 'libvips-tools': ' VIPS är ett effektivt bildbehandlingssystem. Det fungerar bra med stora\n bilder, även sådana som är större än datorns RAM-minne, och för arbete\n med färg. Det kan utföra många bildmanipulationer mycket snabbare än\n andra paket som ImageMagick och GIMP och har specialfunktioner som att\n skapa en enda ”mosaikbild” av flera delar.\n .\n VIPS består av två huvudkomponenter, ett bildbehandlingsbibliotek med\n vissa kommandoradsverktyg och ett kalkylbladsliknande grafiskt gränssnitt.\n Det grafiska gränssnittet finns i paketet nip2.\n .\n Detta paket innehåller flera kommandoradsverktyg som gör det möjligt att\n använda vissa VIPS-funktioner från skalskript eller kommandoraden.'}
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
  (ROOT/'DDTP-nonqt-review-276.json').write_text(json.dumps(evidence,ensure_ascii=False,indent=2)+'\n')
  print('Requeued',len(jobs),'exact revisions for separate local comparison')
 finally:db.close()
if __name__=='__main__':main()
