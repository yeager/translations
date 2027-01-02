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

TEXT={'libhash-case-perl': ('Basklass för hashar med krav på skiftläge i nycklar', 'Corrected key case versus size and hash semantics.'), 'libsys-statistics-linux-perl': ('Perl-modul för insamling av systemstatistik', 'Clarified system statistics wording.'), 'translate-shell': ('Översättare för kommandoraden med Google Translate med flera', 'Corrected command-line translator grammar.'), 'tuxpaint-data': ('Datafiler för Tux Paint, ett ritprogram för barn', 'Corrected drawing program wording and extensibility.'), 'autogen': ('Automatisk generator för textfiler', 'Corrected code generation and header terminology.'), 'libmp3-tag-perl': ('Perl-modul för att läsa taggar i MP3-ljudfiler', 'Corrected wrapper module and tag handling.'), 'libio-all-perl': ('Perl-modul för enhetliga IO-operationer', 'Corrected IO interface terminology.'), 'liblog-report-optional-perl': ('Omslagsmodul för Log::Report och Log::Report::Minimal', 'Clarified optional logging dependency.')}
PINNED={'libhash-case-perl': ('21e751afcb041167d025188a2089b1d90232d65e3b7a3012e623d3f5139d236e', 'e77a0851491f56e17d5e367820cc665a158026a2b436d162980eb183b329a213'), 'libsys-statistics-linux-perl': ('b86347ba8137bd8b2f8af0c350881680fc7c77a01c48494ffa6d1716c88266d5', 'c190a6c311d803b3efef7206ff886f53a10ad7c11b6b54e6e6b5d419d3c8b46d'), 'translate-shell': ('89f2534f9b884785ebf3a98fc6a8d551c3c211db9480d6d37a63fbbb820ec413', '760b22b9dc1be2dee0ea61110c1ec10d921065c2dd79fcea77039d51628000d4'), 'tuxpaint-data': ('e9f71bbb975e19d537fb7f99d0e1142c5e50ad9de4f69a1ee8946256747004f7', 'f2217e85eeb8928a76d9fcd5742218e4778ae8938821a284c24d1cdd61972a5c'), 'autogen': ('49dbc2afe0133651568814a287450b7bf213faccf36aac706723436fa78071e0', '6c5b69e017a4d0114767fb15c9522dba09ca722154687345599d441f1efc53a1'), 'libmp3-tag-perl': ('02bc26bc1b00cabeb4ed200fc2b327027a849ec758d4802d94369678a152f137', '9e222721fc4ab1a4c1125fdf4107fc5b6d9ccf7ea9c8d30ddd94358e314c1f68'), 'libio-all-perl': ('2e07f3063a406f716035d1a4139ca50acf81cd3051aed2c3df0dadc382958f31', 'cd48a2959acd15f513509920a311ea619112e0871772984d69b33da4591b85c2'), 'liblog-report-optional-perl': ('ed56d2c6b7d31acc39dbcb4bd18e9516e244e7854567f3b1046ba3d8d8bf5d27', '89f5313927ef6c4ebc9587ac6653a5d4b88fb909dba1bef8b8970621ab3e78fb')}
LONGS={'libhash-case-perl': ' Hash::Case är basklass för olika klasser som kopplar in särskild hantering\n av skiftläget i nycklar. Skillnaderna i implementation är viktiga att\n känna till. Lower och Upper är kopplade till inbyggda hashar som inte\n behöver dolda fält eller andra hjälpdata. En Preserve-hash skapar\n faktiskt tre hashar.', 'libsys-statistics-linux-perl': ' Sys::Statistics::Linux är en Perl-modul som tillhandahåller ett enkelt\n gränssnitt för att hämta information om ett Linux-system i drift,\n däribland aktuell processorbelastning, minnesanvändning samt nätverks-\n och diskstatistik.', 'translate-shell': ' Translate Shell (tidigare Google Translate CLI) är en översättare för\n kommandoraden som använder Google Translate (standard), Bing Translator,\n Yandex.Translate och Apertium. Det ger enkel tillgång till en av dessa\n översättningsmotorer i terminalen.', 'tuxpaint-data': ' Tux Paint är tänkt att vara ett enkelt ritprogram för små barn. Det är\n avsett att vara roligt och lätt att använda. Ljudeffekter och en tecknad\n figur hjälper användaren att förstå vad som händer och håller barnen\n underhållna.\n .\n Tux Paint kan utökas. Penslar och former för ”gummistämplar” kan läggas\n till och tas bort. En lärare kan exempelvis lägga till en samling\n djurformer och be eleverna att rita ett ekosystem. Varje form kan ha ett\n ljud som spelas upp och textfakta som visas när barnet väljer formen.\n .\n Det finns ingen direkt åtkomst till datorns underliggande komplexitet.\n Den aktuella bilden behålls när programmet avslutas och visas igen när\n det startas om. För att spara bilder behöver man varken skapa filnamn\n eller använda tangentbordet. En bild öppnas genom att välja den bland\n miniatyrbilder.\n .\n Detta paket innehåller ljud, bilder, teckensnitt och andra data för\n Tux Paint.', 'autogen': ' AutoGen är ett verktyg för att generera programfiler med upprepad text\n och varierande ersättningar. Detta är särskilt värdefullt när flera\n sådana textblock måste hållas synkroniserade.\n .\n Med AutoGen följer ett verktyg som förenklar hanteringen av alternativ\n och uppdateringen av användningstext. Du kan ange flera programattribut,\n ett stort antal alternativ och deras attribut. Verktyget genererar sedan\n all kod som krävs för att tolka och hantera kommandoraden och\n alternativen i initieringsfiler.\n .\n Detta paket innehåller utvecklingsverktygen. libopts25-dev innehåller de\n statiska biblioteken och headerfilerna. libopts25 innehåller de delade\n biblioteken. autogen-doc innehåller PostScript- och HTML-dokumentationen.', 'libmp3-tag-perl': ' MP3::Tag är en omslagsmodul för att läsa olika taggar i MP3-filer. Den ger\n enkel åtkomst till funktionerna i de separata moduler som hanterar\n läsning och skrivning av taggarna.\n .\n För närvarande stöds MP3::Tag::ID3v1 och MP3::Tag::ID3v2.', 'libio-all-perl': ' IO::All samlar Perl-moduler för IO i ett enda objektorienterat gränssnitt\n för att förenkla vanliga IO-operationer i Perl. Det exporterar en enda\n funktion som heter io och returnerar ett nytt IO::All-objekt.\n .\n IO::All-objektet är en proxy för IO::File, IO::Dir, IO::Socket, IO::String,\n Tie::File, File::Spec, File::Path och File::ReadBackwards samt alla DBM- och\n MLDBM-moduler. Du kan använda de flesta metoderna i dessa klasser och i\n IO::Handle, som de ärver från. IO::All lägger till dussintals andra\n användbara metoder, däribland funktioner för filstatus och filhantering.', 'liblog-report-optional-perl': ' Log::Report::Optional gör det möjligt för bibliotek (hjälpmoduler) att\n bero på en liten modul i stället för hela Log-Report-distributionen.\n Log::Report används fullt ut först när huvudprogrammet använder modulen.\n Då använder även modulen som använder ”Optional” hela Log::Report.\n Annars används den nedbantade versionen Log::Report::Minimal.'}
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
  (ROOT/'DDTP-nonqt-review-273.json').write_text(json.dumps(evidence,ensure_ascii=False,indent=2)+'\n')
  print('Requeued',len(jobs),'exact revisions for separate local comparison')
 finally:db.close()
if __name__=='__main__':main()
