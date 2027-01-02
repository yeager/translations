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

TEXT={'librun-parts-perl': ('Tillhandahåller run-parts-funktionalitet i Perl', 'Clarified backend and file matching.'), 'libxml-regexp-perl': ('Perl-modul med reguljära uttryck för XML-token', 'Corrected token and specification wording.'), 'libhash-merge-simple-perl': ('Perl-modul för enkel sammanslagning av två eller flera hashvärden', 'Corrected hash merging grammar.'), 'libjdom2-java': ('Lättviktigt och snabbt bibliotek för XML', 'Clarified Java document model.'), 'libpod-pom-perl': ('Modul som tillhandahåller en Pod Object Model', 'Clarified object tree and views.'), 'libopenoffice-oodoc-perl': ('Modul för arbete med Open Document Format-filer', 'Corrected document module grammar.'), 'python3-aiosqlite': ('SQLite-bibliotek för Python 3 med asyncio', 'Clarified nonblocking event loop.'), 'fonts-katex': ('Snabb typsättning av matematik för webben (teckensnitt)', 'Corrected KaTeX and math rendering.')}
PINNED={'librun-parts-perl': ('b69ae8c2fc061ad8d0f4de308914dcde0317c723131980fb0ef123680d4ae462', 'be120ef41ea4545733398ec4226d2ab07c09640c771a9a20c8e4d22b8a2d83dd'), 'libxml-regexp-perl': ('4463960da550b7ee3da1510d131ff8ec3e019dea73edf51b36f164ce095776aa', 'ee714f4d4a2863d76246907ec14c0c6c58cd89b8c6ab61acd8b673b015b63444'), 'libhash-merge-simple-perl': ('74a6d769353f701230641c1abebe05bc3809ee30c03afce17f4a45c876338553', 'c8ecf3fc1ba37d6278ac7d94d81db92e99e9272187164688b5294f9547242077'), 'libjdom2-java': ('488cc2b53b0986a72ec13a932673809863fe638b402b8e60f90ac531da65dcef', '0fccf6bcb7d843d381d9c72f6df8d2e9acd7cb995cd0462586487251cc5cdf38'), 'libpod-pom-perl': ('8f3791722128c2ce72800609ddfb56dc1fc561704f90b908fa1bbc46a5c1ec00', 'dc8951f75df4d96bd7aa749a7e910bca41a4a5c213d3b04202747ee96e863adf'), 'libopenoffice-oodoc-perl': ('d1c359ce5b9f1065816c092689d70934133856bb8fede630e7c3127ab2543f99', '8721dffa57ad01a5277b79e41f5cea0ef7df56ccb3ae71489b5a9b8e44a1523c'), 'python3-aiosqlite': ('b7920ed4e518fcde5a0a69ce0306dad81786be6e83495e5608285cc27c33d298', 'e99e46a3e03039d29bfdc2e000f2fe778e411f39a69cb03a932fd9174e2cbe1e'), 'fonts-katex': ('8f09eff124ee7f9b192313dab50eef63e639252d6d2779d0f2d41330b00c4921', '4e29fae7030a998d0b831762bd118826ed903667f96898b8e767620ffa03b24a')}
LONGS={'librun-parts-perl': ' run-parts och därmed Run::Parts kör alla körbara filer som namnges inom de\n begränsningar som beskrivs nedan och som finns i den angivna katalogen. Övriga\n filer och kataloger ignoreras utan meddelande.\n .\n De kan också enbart skriva ut namnen på alla matchande filer (inte begränsat\n till körbara filer, men ignorerar svartlistade filer som t.ex.\n säkerhetskopieringsfiler), men utan att faktiskt köra dem.\n .\n Run::Parts innehåller två implementationer av bakänden. Run::Parts::Debian\n använder faktiskt /bin/run-parts och Run::Parts::Perl är en ren\n Perl-implementering av en grundläggande uppsättning av run-parts-funktioner.\n .\n På Debian använder Run::Parts Run::Parts::Debian som standard. Du kan också uttryckligen välja vilken bakände som ska användas.', 'libxml-regexp-perl': ' Modulen XML::RegExp tillhandahåller reguljära uttryck för följande XML-token:\n BaseChar, Ideographic, Letter, Digit, Extender, CombiningChar, NameChar,\n EntityRef, CharRef, Reference, Name, NmToken och AttValue.\n .\n Definitionerna av dessa token hämtades från XML-specifikationen (Extensible\n Markup Language 1.0) på http://www.w3.org/TR/REC-xml.\n .\n Innehåller även reguljära uttryck för följande token från XML\n Namespaces-specifikationen på http://www.w3.org/TR/REC-xml-names: NCNameChar,\n NCName, QName, Prefix och LocalPart.', 'libhash-merge-simple-perl': ' Hash::Merge::Simple kommer rekursivt att slå samman två eller flera hashvärden\n och returnera resultatet som en ny hashreferens. Sammanfogningsfunktionen\n kommer att gå nedåt och slå samman hashvärden som finns under samma nod i både\n vänster och höger hash, men försöker inte kombinera arrayer, objekt, skalärer\n eller något annat. Det högra hashvärdet har också företräde och ersätter det\n som fanns i det vänstra hashvärdet om en konflikt uppstår.\n .\n Den här koden är baserad på Catalyst::Utils, men har modifierats för att hantera\n sammanslagning av mer än två hashvärden samtidigt.', 'libjdom2-java': ' JDOM är, helt enkelt, en Java-representation av ett XML-dokument. JDOM\n erbjuder ett sätt att representera dokumentet för enkel och effektiv läsning,\n bearbetning och skrivning. Det har ett enkelt API, är lättviktigt och snabbt\n och är optimerat för Java-programmerare. Det är ett alternativ till DOM och\n SAX, även om det integreras väl med både DOM och SAX.', 'libpod-pom-perl': ' Pod::POM är en Perl-parser för Pod-dokument som exponerar en objektmodell som\n kallas Pod Object Model. Objektmodellen genereras som ett hierarkiskt träd av\n noder, som vart och ett representerar ett annat element i det ursprungliga\n dokumentet. Trädet kan genomsökas manuellt och noderna kan undersökas, skrivas\n ut eller på annat sätt manipuleras. Pod::POM tillhandahåller också\n visningsobjekt, som automatiskt kan genomsöka trädet, eller delar av det, och\n generera en utdatarepresentation i en eller annan form.', 'libopenoffice-oodoc-perl': ' OpenOffice::OODoc är en Perl-modul för att läsa och skriva filer som\n följer OASIS Open Document Format for Office Applications (ODF), även känt som\n standarden ISO/IEC 26300:2006. Den tillhandahåller ett högnivåspråk som är\n dokumentorienterat och isolerar programmeraren från detaljerna i filformatet.\n .\n Den här modulen kan bearbeta olika dokumenttyper (texter, kalkylblad,\n presentationer och ritningar). Den kan hämta eller uppdatera stilar och\n bilder, dokumentmetadata samt textinnehåll.', 'python3-aiosqlite': ' En Python 3-modul för att använda sqlite med asyncio. Den tillåter interaktion\n med SQLite-databaser på asyncio:s huvudsakliga händelseloop utan att\n blockera körning av andra koroutiner i väntan på frågor eller hämtning av data.\n .\n Detta paket installerar biblioteket för Python 3.', 'fonts-katex': ' KaTeX är ett snabbt, lättanvänt JavaScript-bibliotek för återgivning av matematisk TeX-kod\n på webben.\n .\n KaTeX stöder alla större webbläsare, inklusive Chrome, Safari, Firefox, Opera,\n Edge och IE 9 - IE 11.\n .\n Paketet tillhandahåller teckensnitt från KaTeX-projektet.'}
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
  (ROOT/'DDTP-nonqt-review-270.json').write_text(json.dumps(evidence,ensure_ascii=False,indent=2)+'\n')
  print('Requeued',len(jobs),'exact revisions for separate local comparison')
 finally:db.close()
if __name__=='__main__':main()
