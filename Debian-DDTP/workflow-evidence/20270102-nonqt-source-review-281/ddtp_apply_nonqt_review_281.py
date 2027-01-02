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

TEXT={'libtest-fatal-perl': ('Modul för testning av kod med undantag', 'Refined wording and source punctuation after QA warning review.'), 'dupeguru': ('GUI-verktyg för att hitta dubblettfiler i ett system', 'Refined wording and source punctuation after QA warning review.'), 'libobject-realize-later-perl': ('Perl-modul för uppskjuten skapelse av objekt', 'Refined wording and source punctuation after QA warning review.'), 'translate-shell': ('Översättare för kommandoraden med Google Translate m.fl.', 'Refined wording and source punctuation after QA warning review.'), 'libio-all-perl': ('Perl-modul för enhetliga IO-operationer', 'Refined wording and source punctuation after QA warning review.'), 'libspring-oxm-java': ('Modulärt Java/J2EE-ramverk – objekt/XML-mappning', 'Refined wording and source punctuation after QA warning review.'), 'scilab': ('Vetenskapligt programpaket för numeriska beräkningar', 'Refined wording and source punctuation after QA warning review.'), 'libvips-tools': ('Bildbehandlingssystem för mycket stora bilder – verktyg', 'Refined wording and source punctuation after QA warning review.'), 'libbluray-dev': ('Bibliotek med stöd för Blu-ray-uppspelning (utvecklingsfiler)', 'Refined wording and source punctuation after QA warning review.'), 'python3-ijson': ('Händelsedriven JSON-tolk (Python 3-version)', 'Refined wording and source punctuation after QA warning review.'), 'libayatana-ido3-dev': ('Komponenter och andra objekt för Ayatana Indicators – utvecklingsfiler', 'Refined wording and source punctuation after QA warning review.'), 'libsdl3-image0': ('Bibliotek för bildinläsning till Simple DirectMedia Layer 3', 'Refined wording and source punctuation after QA warning review.')}
PINNED={'libtest-fatal-perl': ('4b803df4abfdae1c7a37ae63c9389b8efc820ca9ce38ec49dc5806dd4efc09dc', '15c7a7d0cc4ac86c04840517e78a3eaecbdeffb7fe039b942e2d86204a2595c8'), 'dupeguru': ('3d15592f64f8d1de901e80bbffe54f36e8d302752b8c58f502248373e1457117', 'f837fa5d6bd0a233330a667c3924410298fa4b5c8b081a833fefcee991b0f049'), 'libobject-realize-later-perl': ('e4792588179a4032777354a04845753603610b45624688c6d267363e9b599e36', '5843caec215cb4cae793b48b5dd22aea12ef811a5c434b9a9bf8e4b7f740b92e'), 'translate-shell': ('89f2534f9b884785ebf3a98fc6a8d551c3c211db9480d6d37a63fbbb820ec413', '2e41eb070c94bc58ad123685208e4043b07250ae3a1754591458f789956aa26f'), 'libio-all-perl': ('2e07f3063a406f716035d1a4139ca50acf81cd3051aed2c3df0dadc382958f31', 'a493bd5e4d07f755c12fbd1eb86088f7926ed331a01cbbedd202c59c0a9ffdc3'), 'libspring-oxm-java': ('c57b6afd6a481c0925a05c59ebd4a3fe166bdf1212f30636134af0382478255e', 'd8ad5c1103852685a5b463de4e0812292ba92d195eb97db7ec9e963722859aab'), 'scilab': ('57078e0a60ac93e09eec5c8362b18407cc2ea4cc48e194014a6ac21429c5e60f', '9ebcdca4d1770d12af919227c88b665de455db8bcd7bfdede442d40d4a83cc65'), 'libvips-tools': ('4fa10cba26cff28f0d2f2be698921b1b6ec36aa1b87a232a64acd1f228962456', '4d3482d4a4b3d4504b860720247418e26f415e91218b6bf638f757077e51253a'), 'libbluray-dev': ('cf4f639bd40fa96afbbf0d9e57cfe67079434b638211e091ac8b798a0c552352', '0318d5a86ec4b5570661c9289090bb7edbea5fee46f7ab7a9aa8801d6b631810'), 'python3-ijson': ('5e78af78b6beebd28c98da3d39513f6e16d6d1b12d5e6d6046c692e3099a51a6', 'ffa17a40f9aa60e32504308a0ea05f47367d427c8c1021a4cb41f220a5ec4512'), 'libayatana-ido3-dev': ('bcf8da96f7a8ab32d952f864e1fe902b54618e1432a32602ffef046a06912fd6', 'f36ee16a2404a029a8c9a2bbbe3b90dbfe5f73150eb7aeeae0f68e88f94418cf'), 'libsdl3-image0': ('ab6f5d060f609679c909ef385c8f6cd6c6b58a60bab5c21e59057eeef463a3b9', '7faedf8345136d7b23d6c54a6c46bf28ba65505716ea918dff6b948415e834e9')}
LONGS={'libtest-fatal-perl': ' Test::Fatal är ett alternativ till det populära Test::Exception. Det gör\n mycket mindre men bör ge större flexibilitet vid testning av kod som\n kastar undantag, med ungefär lika mycket kod att skriva.\n .\n Som standard exporterar det en rutin: exception.', 'dupeguru': ' dupeGuru är ett verktyg för att hitta dubblettfiler på datorn.\n .\n Det kan skanna antingen filnamn eller innehåll. Vid skanning av filnamn\n används en algoritm för ungefärlig matchning som kan hitta dubbla filnamn\n även när de inte är exakt lika.\n .\n dupeGuru kan anpassas: dess matchningsmotor kan hitta just den typ av\n dubbletter som du söker.', 'libobject-realize-later-perl': ' Klassen Object::Realize::Later hjälper till att implementera transparent\n framställning av objektdata på begäran. Detta är besläktat med teknikerna för\n automatisk laddning av data, den mindre kända motsvarigheten till automatisk\n laddning av funktionalitet.\n .\n Framställning på begäran har ett syfte: att förbättra prestandan. Varför lägga\n kostbar tid på att skapa ett objekt när dess data aldrig (eller ännu inte)\n används? I interaktiva program kan uppskjuten framställning påskynda\n uppstarten. Objekten skapas när de används, så arbetet fördelas över tid.', 'translate-shell': ' Translate Shell (tidigare Google Translate CLI) är en översättare för\n kommandoraden som använder Google Translate (standard), Bing Translator,\n Yandex.Translate och Apertium. Det ger enkel tillgång till en av dessa\n översättningsmotorer i terminalen.', 'libio-all-perl': ' IO::All samlar Perl:s IO-moduler för IO i ett enda objektorienterat gränssnitt\n för att förenkla vanliga IO-operationer i Perl avsevärt. Det exporterar en enda\n funktion som heter io och returnerar ett nytt IO::All-objekt. Det objektet kan göra allt!\n .\n IO::All-objektet är en proxy för IO::File, IO::Dir, IO::Socket, IO::String,\n Tie::File, File::Spec, File::Path och File::ReadBackwards samt alla DBM- och\n MLDBM-moduler. Du kan använda de flesta metoderna i dessa klasser och i\n IO::Handle, som de ärver från. IO::All lägger till dussintals andra\n användbara metoder, däribland funktioner för filstatus och filhantering.', 'libspring-oxm-java': ' Spring är ett skiktat Java/J2EE-ramverk för programutveckling som ger\n Java-utvecklare stor frihet och samtidigt tillhandahåller väldokumenterade,\n lättanvända lösningar för vanliga arbetssätt inom branschen.\n .\n Detta paket tillhandahåller org.springframework.oxm.jar: stöd för serialisering\n och deserialisering av XML med JAXB-kontext och JiBX-bindningsfabriker.', 'scilab': ' Scilab är ett matrisbaserat vetenskapligt programpaket. Scilab innehåller\n hundratals inbyggda matematiska funktioner, innehållsrika datastrukturer\n (inklusive polynom, rationella tal, linjära system och listor) och levereras\n med ett antal specialiserade verktygslådor för reglering, signalbehandling\n ...\n .\n Detta paket tillhandahåller också Xcos, en grafisk redigerare för att\n utforma modeller av hybrida dynamiska system. Modeller kan utformas, läsas\n in, sparas, kompileras och simuleras.\n Xcos är en stabil och effektiv lösning för industrins och akademins behov\n och ger funktioner för modellering av mekaniska system (fordon, flyg),\n hydraulikkretsar (dammar, rörmodellering), reglersystem ... Stöd för\n Modelica ingår också.\n .\n För en minimal version av Scilab, installera paketet "scilab-cli".', 'libvips-tools': ' VIPS är ett effektivt bildbehandlingssystem. Det fungerar bra med stora\n bilder, även sådana som är större än datorns RAM-minne, och för arbete\n med färg. Det kan utföra många bildmanipulationer mycket snabbare än\n andra paket som ImageMagick och GIMP och har specialfunktioner som att\n skapa en enda ”mosaikbild” av flera delar.\n .\n VIPS består av två huvudkomponenter: ett bildbehandlingsbibliotek med\n vissa kommandoradsverktyg och ett kalkylbladsliknande grafiskt gränssnitt.\n Det grafiska gränssnittet finns i paketet nip2.\n .\n Detta paket innehåller flera kommandoradsverktyg som gör det möjligt att\n använda vissa VIPS-funktioner från skalskript eller kommandoraden.', 'libbluray-dev': ' libbluray är ett bibliotek med öppen källkod för uppspelning av\n Blu-ray-skivor i mediespelare som VLC och MPlayer. Forskningsprojektet\n utvecklas av ett internationellt team av utvecklare från Doom9. libbluray\n integrerar navigering, tolkning av spellistor, menyer och BD-J.\n .\n Obs: De flesta kommersiella Blu-ray-skivor är begränsade med AACS- eller\n BD+-teknik och biblioteket räcker inte för att spela upp dessa skivor.\n .\n Detta paket tillhandahåller de filer som behövs för utveckling.', 'python3-ijson': ' Ijson är en iterativ, händelsedriven JSON-tolk med ett standardgränssnitt\n för Python-iteratorer. Principen liknar en Java SAX-tolk: användaren kan\n tolka ett dokument löpande utan att lagra hela objektet i minnet.\n .\n Detta paket installerar biblioteket för Python 3.', 'libayatana-ido3-dev': ' Delat bibliotek som tillhandahåller extra GTK-menyalternativ för visning i\n systemet Ayatana Indicators\n .\n Detta paket innehåller filer som behövs för att bygga GTK+ 3-program med\n stöd för Ayatana Indicators.', 'libsdl3-image0': ' Detta är ett enkelt bibliotek för att läsa in bilder i olika format som\n SDL-ytor. Det stöder formaten: BMP, GIF, JPEG, LBM, PCX, PNG, PNM, TGA,\n TIFF, WEBP, XPM och XV.\n .\n Detta paket innehåller det delade biblioteket.'}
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
   row=db.execute("select item from jobs where package=? and source=? and candidate=? and status='assistant_compared'",(name,source,old)).fetchone()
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
     row=db.execute("select release from jobs where package=? and source=? and candidate=? and status='assistant_compared'",(name,source,old)).fetchone()
     assert row
     existing=db.execute('select status,evidence from jobs where package=? and source=? and candidate=?',(name,source,new)).fetchone()
     assert not existing or existing[0]=='superseded',(name,existing and existing[0])
     flag(name,'source_comparison',note,source,old)
     assert db.execute("update jobs set status='superseded',retry=0 where package=? and source=? and candidate=? and status='assistant_compared'",(name,source,old)).rowcount==1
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
  (ROOT/'DDTP-nonqt-review-281.json').write_text(json.dumps(evidence,ensure_ascii=False,indent=2)+'\n')
  print('Requeued',len(jobs),'exact revisions for separate local comparison')
 finally:db.close()
if __name__=='__main__':main()
