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

TEXT={'gnome-epub-thumbnailer': ('Miniatyrbildsgenerator för EPUB- och MOBI-böcker', 'Corrected thumbnail preview and format names.'), 'lxhotkey-core': ('Lättviktigt verktyg för globala snabbtangenter', 'Clarified global shortcuts and plugin requirements.'), 'tealdeer': ('Förenklade, exempelbaserade och gemenskapsdrivna manualsidor', 'Clarified community-driven command examples.'), 'freecad': ('Utbyggbart CAx-program med öppen källkod', 'Corrected CAD/CAM and application extension terminology.'), 'libfs6': ('Bibliotek för X11:s teckensnittstjänster', 'Clarified font service and clients.'), 'lxsession-default-apps': ('Verktyg för att konfigurera lxsession och dess standardprogram', 'Clarified default session applications.'), 'php-gmp': ('GMP-modul för PHP [standard]', 'Corrected default PHP dependency version.'), 'python3-locket': ('Filbaserade lås för Python 3 för Linux och Windows', 'Clarified shared file lock paths.')}
PINNED={'gnome-epub-thumbnailer': ('b9b6ba8fcf3b2169d23e6cdf57418af291964ea3890dc767ad2bcb43879fc961', 'ad60ea9dfdfc6527736f652b42899cd834c221d049e0404cc48d8cc016a9a1e2'), 'lxhotkey-core': ('e0a78bb428834a42ac6b4016b9ec8299cf856eef8fe63250c57accaab19060e3', '22ba294b8251018d1817b16ca44789b862e3a315d1e0aed743da6e091f0baada'), 'tealdeer': ('ef0c85a993dd9e3c576ec11d39976a8275b227bb594364ce27559aa4a9bd2822', '009c77be1b02d564684e732f815e531d84c7a7ab4305e5a088114cfdffb2f6ab'), 'freecad': ('dfddbeb9438afe9a3e936e19b5574bb149a64bb9364ef0e1f08df23d6cde1c12', 'ab9cb7aa8c8498864e2e241a39229f23a7df20c83ae0afcdbcbd9dece243a73f'), 'libfs6': ('9cd0858331cdbd5108566c43c6be77ae962734a99ef6e0d6795cd4f9a36ebb15', '3cba43aae276f5af91fa4558f56ea472dfc2ea9d80480d905ede2dfb8707fbe7'), 'lxsession-default-apps': ('52294215f4ba251978c080875bafda7f4dbecc5ec815716fe0b555690d4a9427', 'fcf1ab765092ca0491f2b023f99c331d27b169d05592087b4695bfba3282f10d'), 'php-gmp': ('e6924c18a179544d14afb44206c034161192c6f0284664232618b22aeac9dfc0', '7898611416919b13de556d37172347c5ae0f1e5d706088163ef6651241d0d894'), 'python3-locket': ('decafdc9af4379ae4dcea9a53def599fc8374aa3859e857e331669435cedc537', '4686fd0ae06a29555673879327cbb5ef13ca6364318bd9f663fb9e11546f9f19')}
LONGS={'gnome-epub-thumbnailer': ' Visar förhandsminiatyrbilder av EPUB- och MOBI-filer i Nautilus.', 'lxhotkey-core': ' LXHotkey är ett allmänt program för Lightweight X11 Desktop Environment\n (LXDE) som gör det möjligt att visa och ändra globala snabbtangenter för\n fönsterhanterarens åtgärder, även sådana som startar program.\n .\n Paketet innehåller inga insticksprogram och gör därför troligen inget\n användbart om du inte också installerar ett insticksprogram för din\n fönsterhanterare och eventuellt ett grafiskt insticksprogram (GUI).', 'tealdeer': ' tealdeer är en mycket snabb CLI-implementering av tldr, de gemensamt underhållna kortfattade guiderna för konsolkommandon.\n .\n Den körbara filen heter tldr.', 'freecad': ' För 3D-utskrifter, CNC-fräsning eller manuell montering av komplicerade\n konstruktioner behövs en formell specifikation av arbetsstycket, dess delar\n och hur de passar ihop. Processen kallas Computer-Aided Design (CAD).\n Att omvandla en CAD-modell till instruktioner som en maskin kan utföra\n kallas Computer-Aided Manufacturing (CAM). FreeCAD kan göra båda, med\n något bättre stöd för CAD än för CAM.\n .\n FreeCAD är en plattformsoberoende CAx-miljö för snabb\n applikationsutveckling (RAD) med öppen källkod, baserad på OpenCasCade, Qt och\n Python. Den har bland annat makroinspelning, arbetsbänkar, möjlighet att\n köras som server och dynamiskt laddningsbara programtillägg.\n .\n FreeCAD kan för närvarande importera och visa CAD-modeller i IGES-,\n STEP- och BRep-format samt polygonmodeller i STL-, BMS-, AST- och\n Wavefront OBJ-format. Redigerings- och modelleringsfunktionerna är ännu\n något begränsade.\n .\n Detta är ett metapaket för FreeCAD:s komponentpaket.', 'libfs6': ' libFS, biblioteket för Font Services, tillhandahåller olika funktioner som är\n användbara för X11-teckensnittsservrar, och klienter som ansluter till\n teckensnittsservrar. Det används inte utanför dessa implementationer.\n .\n Mer information om X.Org finns på <URL:http://www.X.org>\n .\n Denna modul finns på git://anongit.freedesktop.org/git/xorg/lib/libFS', 'lxsession-default-apps': ' LXSession är standardsessionshanteraren för den lätta X11-skrivbordsmiljön\n (LXDE).\n .\n LXSession-Default-Apps är ett verktyg för att konfigurera lxsession och dess\n standardprogram.', 'php-gmp': ' Detta paket tillhandahåller en GMP-modul för PHP.\n .\n PHP (rekursiv akronym för PHP: Hypertext Preprocessor) är ett allmänt använt\n skriptspråk med öppen källkod som är särskilt lämpat för webbutveckling och\n kan inbäddas i HTML.\n .\n Detta paket är ett beroendepaket, som beror på standardversionen av PHP (för\n närvarande 8.6).', 'python3-locket': ' Locket implementerar ett lås som kan användas av flera processer om de använder samma sökväg.\n .\n Detta innehåller Python 3-versionen'}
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
  (ROOT/'DDTP-nonqt-review-250.json').write_text(json.dumps(evidence,ensure_ascii=False,indent=2)+'\n')
  print('Requeued',len(jobs),'exact revisions for separate local comparison')
 finally:db.close()
if __name__=='__main__':main()
