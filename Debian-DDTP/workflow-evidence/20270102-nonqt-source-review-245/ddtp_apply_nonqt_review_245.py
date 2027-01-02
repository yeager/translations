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

TEXT={'librelaxng-datatype-java': ('Java-gränssnitt för datatyper i RELAX NG', 'Corrected datatype interface description.'), 'fonts-roboto': ('Metapaket för Roboto-teckensnitten', 'Corrected font family and metapackage terminology.'), 'icedtea-netx': ('Implementering av Java Network Launching Protocol (JNLP)', 'Clarified upstream fork and certificate storage.'), 'libdata-perl-perl': ('Klasser för grundläggande Perl-datatyper', 'Clarified wrapped types and input validation.'), 'libdtkcommon': ('Gemensamma DTK-filer', 'Clarified shared DTK settings.'), 'libhttp-headers-fast-perl': ('Snabbare implementering av HTTP::Headers', 'Corrected class pronoun and parsing terminology.'), 'libhttp-multipartparser-perl': ('HTTP-parser för multipart MIME', 'Corrected low-level API terminology.'), 'libtagsoup-java': ('SAX-kompatibel parser för verklig HTML', 'Clarified on-the-fly parsing and structured output.')}
PINNED={'librelaxng-datatype-java': ('8111fde1a03763dd3f0d2dbcba52155cf3199e8bc44b803512bfa1a5a360ac28', '54b7bde041e41b96bbbd6e4c8570ce86fc4495a207630b1ac1c0dfee1dfe36f9'), 'fonts-roboto': ('9c6698dc830fb1914c581159d7770c97e900348b4ec68260079fd3b95827b103', '8483c33e4b05f8c9f838b5c083a2523b7d879f6a9652e23d5f4586f0bbf8035a'), 'icedtea-netx': ('d28bb0f45128519c494b29a215cb2ce82efa025494333401e421a14f6c7de93c', '1058a1605d42b96b88b90f738442e21ceac6bcf21d7a1918ddfca574a1fb2ee5'), 'libdata-perl-perl': ('2715927afaea411696b6a26a4a6e29915b24265b54fbce5cd18e6b291ac05c2c', '4c65910e0cbbd9b4e372bb4549a2f56d4e7b3bb6d93a8d3c2da78184e0b9059e'), 'libdtkcommon': ('5f3abb02bf1fda168504af360c0197c435a1271cb662e3fe95b4ef84f2fb7cf5', 'd0df5e4e083ec6aca28330f30c3cc596aae88e7131ba600f7945a848aa4ebc46'), 'libhttp-headers-fast-perl': ('16783248f9f84bd2ef22807cffb401a30d38df3c9c730ecfd9988616f38261d7', '0971c1bd6d4ea2b4e49cd718a20cd5376b30edb8fa658d672428679f8b991b6f'), 'libhttp-multipartparser-perl': ('366285e4dc3ba45e17503fb1bb77d76021bc9c022ad446ca5d7e6a06155fe4ce', '5aadaf9d26d8e4673ddaf988e9ff3c2b64fdd8fed096bd77163f76bb523468c7'), 'libtagsoup-java': ('dc52c55b83c042ca9ee3eee8205b7d694216e1111e1b1e162353715ff434fcba', '632f15f84c7821ce724f29aacaba87d8ab31226cb3330804f57b958fb097acc4')}
LONGS={'librelaxng-datatype-java': ' RELAX NG är ett schemaspråk för XML. Det här biblioteket är ett Java-gränssnitt\n för att beskriva datatyper inom RELAX NG.', 'fonts-roboto': ' Roboto är Googles signaturfamilj av teckensnitt, standardteckensnittet i Android\n och ChromeOS och det rekommenderade teckensnittet för Googles visuella språk\n Material Design.\n .\n Roboto stöder alla latinska, kyrilliska och grekiska tecken i Unicode 7.0 samt\n valutasymbolen för den georgiska larin, som ska publiceras i Unicode 8.0.', 'icedtea-netx': ' NetX erbjuder en direkt ersättare för javaws (Java Web Start). Eftersom\n underhållet av ursprungliga NetX har upphört, är IcedTea Web-projektet värd för en avknoppning av\n den ursprungliga koden. Men eftersom icedtea-web har utvecklats till en\n komplex uppsättning verktyg, tillägg och tester, har det nu bara några få\n rader kod gemensamt med den ursprungliga implementeringen.\n .\n IcedTeas NetX stöder för närvarande verifiering av signerade JAR-filer,\n lagring av betrodda certifikat, kontroll av systemcertifikatlagring och\n tillhandahåller de tjänster som anges av JNLP-API:t.', 'libdata-perl-perl': ' Data::Perl är en samling klasser som omsluter grundläggande datatyper som\n finns i Perl. Dessa klasser och metoder, som de ser ut i dag, är ett försök\n att spegla funktionaliteten som tillhandahålls av Mooses Native Traits. En\n viktig sak att notera är att ingen av klasserna för närvarande validerar\n konstruktorns indata.', 'libdtkcommon': ' dtkcommon innehåller en samling gemensamma filer (scheman, konfigurationer) för\n inställningar som delas av dtk-bibliotek.\n .\n Detta paket är en del av DDE (Deepin Desktop Environment).', 'libhttp-headers-fast-perl': ' HTTP::Headers::Fast är en Perl-klass för att tolka och skriva HTTP-rubriker.\n .\n Den har samma gränssnitt som HTTP::Headers men är snabbare.', 'libhttp-multipartparser-perl': ' Modulen HTTP::MultiPartParser tillhandahåller ett API på låg nivå för bearbetning\n av multipart MIME-dataströmmar som överensstämmer med multipart-typer enligt\n definitionen i RFC 2616 <http://tools.ietf.org/html/rfc2616#section-3.7.2>.', 'libtagsoup-java': ' TagSoup är en SAX-kompatibel parser skriven i Java som, i stället för att\n analysera välformaterad eller giltig XML, analyserar HTML som den förekommer i\n verkligheten: dålig, otäck och brutal, men ofta långt ifrån kort. TagSoup är\n utformad för personer som måste bearbeta det här material med hjälp av något\n som liknar en rationell applikationsdesign.\n .\n Genom att tillhandahålla ett SAX-gränssnitt gör det det möjligt att använda\n standardverktyg för XML även på den sämsta HTML-koden. TagSoup innehåller\n också en kommandoradsprocessor som läser HTML-filer och kan generera antingen\n ren HTML eller välformaterad XML som ligger nära XHTML.\n .\n TagSoup är utformat som en parser, inte som en hel applikation. Det är inte\n avsett att permanent rensa bort felaktig HTML, som HTML Tidy gör, utan endast\n att analysera den under bearbetningen. Därför konverterar det inte presentations-HTML\n till CSS eller något liknande. Det garanterar välstrukturerade resultat:\n taggarna kommer att hamna korrekt inbäddade, standardattribut kommer att visas\n på rätt sätt och så vidare.'}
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
  (ROOT/'DDTP-nonqt-review-245.json').write_text(json.dumps(evidence,ensure_ascii=False,indent=2)+'\n')
  print('Requeued',len(jobs),'exact revisions for separate local comparison')
 finally:db.close()
if __name__=='__main__':main()
