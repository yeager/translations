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

TEXT={'python3-colormath': ('Abstraherar vanliga färgberäkningar (Python 3)', 'Corrected color mathematics, spaces and conversions.'), 'python3-spectra': ('Enkla färgskalor och färgkonvertering för Python (Python 3)', 'Corrected color scale operations.'), 'libgtkspellmm-3.0-0v5': ('C++-omslagsbibliotek för GtkSpell (delade bibliotek)', 'Clarified spell checking interaction.'), 'libjgoodies-looks-java': ('Bibliotek med implementationer av Swing-utseenden', 'Corrected JGoodies name and Swing appearance.'), 'r-cran-fbasics': ('GNU R-paket för finansiell teknik – fBasics', 'Clarified financial engineering and tests.'), 'r-cran-flexmix': ('Flexibel blandningsmodellering', 'Corrected EM steps and mixture model drivers.'), 'r-cran-psych': ('Metoder för psykologisk, psykometrisk och personlighetsforskning', 'Clarified psychometrics terminology.'), 'r-cran-truncnorm': ('Trunkerad normalfördelning för GNU R', 'Clarified truncated distribution functions.')}
PINNED={'python3-colormath': ('735f77af972ea82ba73919de81cec53eee8e347c14e417654cc29c7d14332436', '790a81c844e684ba32aead2c82e7baca2def81e44112795a8099c7e1a5200dc8'), 'python3-spectra': ('68691dda5a5d2d4bbcac9d5825f0799df82d881097ac03be9d38ef548fa7d4c3', 'c3075aaeb14c63ab684c90c272eb0395f27bbc2e14ad6431571d597dac6e5333'), 'libgtkspellmm-3.0-0v5': ('b73113ef5d9e01955ae76fd1fa0583ce10b4f9008132c2ae2a1fdbf00a3757fb', '15c2e5e7d52da662d7d2d2c47a444320ba8d61f514a3a394435de7432bd7e2b3'), 'libjgoodies-looks-java': ('f0d188412ee4e2fde21e2a1fcfda353b9d5ccadb2c3d4f4cf3b65ffc03f64d22', '835e5e5375f9b1ccf16957024ba80ec4c96b2bf4e91c86cc3f2c67dbfd1b0870'), 'r-cran-fbasics': ('42eb3c3e8f598ed3491308ecbe7c224c6734c5cb3511a8c02fbd94252dbe4e1b', '363061913f8716605d1a0bf7b5e8f1039fa5c616de3cf1b9c41a176c2550a6c0'), 'r-cran-flexmix': ('277d1c9d5db4ebcaa9f5919bf769212924f24b77c5bcd908a199c438ae2340b1', 'ce1c0d0d8b87ebde3c760c53882efd7b9d6577be70d1f4715a137ca68cd21ad7'), 'r-cran-psych': ('5a057548ffad1b68f77b2a019b87834e72931cf017d232b391571f4f05b8ad74', 'bb6e8ffec5a1854a71b67869112df0a8ded12c512bd3cec801cf809042bda048'), 'r-cran-truncnorm': ('cedd8649020a8e357341bd2fabcd875714790edceb256bb50f93e6460fca4ef9', '22680a1720123847a0c00696b58d4eda2f6a19c9be127a763fd7cdc38c8275c3')}
LONGS={'python3-colormath': ' python-colormath är en enkel Python-modul som låter användaren slippa hantera\n färgberäkningar direkt. Den stöder ett brett utbud av färgrymder, däribland\n många av CIE:s färgrymder samt RGB, HSL/HSV och CMY/CMYK. Den kan konvertera\n mellan färgrymderna, exempelvis från XYZ till sRGB, från spektraldata till\n XYZ och från CIE Lab till Adobe RGB. Den kan beräkna färgskillnader och\n stöder alla CIE Delta E-funktioner samt CMC. Den stöder kromatisk anpassning\n vid byte av ljuskälla, konvertering mellan RGB och hex i båda riktningarna\n samt 16-bitars RGB.\n .\n Detta paket innehåller Python 3-versionen av biblioteket.', 'python3-spectra': ' Spectra är ett Python-bibliotek som förenklar färgberäkningar, färgskalor\n och konvertering mellan färgrymder. Det stöder färgskalor, färgintervall,\n färgblandning, ljusare och mörkare färger, ökad och minskad mättnad samt\n konvertering till och från flera färgrymder.\n .\n Detta paket innehåller Python 3-versionen av biblioteket.', 'libgtkspellmm-3.0-0v5': ' GtkSpellmm tillhandahåller C++-bindningar för GtkSpells\n stavningskontrollerande bibliotek. GtkSpell tillhandahåller LibreOffice-stil\n för att markera felstavade ord i en grafisk komponent i GtkTextView.\n Om du högerklickar på ett felstavat ord visas en meny med föreslagna\n ersättningar.\n .\n Detta paket innehåller de delade biblioteken.', 'libjgoodies-looks-java': ' JGoodies Looks gör att dina Swing-applikationer och appletar ser bättre ut.\n Paketet består av en Windows-utseende och familjen Plastic-utseenden.\n Dessa har optimerats för läsbarhet, exakt mikrodesign och användbarhet.', 'r-cran-fbasics': ' Detta paket av funktioner för finansiell teknik och\n beräkningsfinans är en del av Rmetrics, en samling paket skrivna och\n sammanställda av Diethelm Wuertz.\n .\n fBasics tillhandahåller grundläggande statistiska tester, distributioner och\n andra verktyg som används i många av Rmetrics-paketen.', 'r-cran-flexmix': ' Ett allmänt ramverk för finita blandningar av regressionsmodeller med EM-algoritmen\n implementeras. E-steget och all datahantering tillhandahålls, medan M-steget\n kan tillhandahållas av användaren för att enkelt definiera nya modeller. Befintliga\n drivrutiner implementerar blandningar av standard linjära modeller, generaliserade\n linjära modeller och modellbaserade kluster.', 'r-cran-psych': ' En verktygslåda för allmänt bruk som ursprungligen utvecklades för\n personlighet, psykometrisk teori och experimentell psykologi. Funktionerna är\n främst avsedda för multivariat analys och skalbyggande med faktoranalys,\n huvudkomponentanalys, klusteranalys och tillförlitlighetsanalys, medan andra\n tillhandahåller grundläggande deskriptiv statistik. Item Response Theory (itemresponsteori)\n utförs med faktoranalys av tetrakoriska och polykoriska korrelationer.\n Funktioner för att analysera data på flera nivåer omfattar statistik inom och\n mellan grupper, inklusive korrelationer och faktoranalys. Validering och\n korsvalidering av skalor som utvecklats med grundläggande\n maskininlärningsalgoritmer tillhandahålls, liksom funktioner för att simulera\n och testa specifika fråge- och teststrukturer. Flera funktioner fungerar som\n ett användbart gränssnitt för strukturell ekvationsmodellering. Grafiska\n visningar av vägdiagram, inklusive medieringsmodeller, faktoranalys och\n strukturella ekvationsmodeller, skapas med grundläggande grafik. Vissa\n funktioner har skrivits för att stödja en bok om psykometrisk teori samt\n publikationer inom personlighetsforskning. Mer information finns på\n <https://personality-project.org/r/>.', 'r-cran-truncnorm': ' Detta GNU R-paket tillhandahåller r/d/p/q-funktioner för den trunkerade\n normalfördelningen.'}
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
  (ROOT/'DDTP-nonqt-review-264.json').write_text(json.dumps(evidence,ensure_ascii=False,indent=2)+'\n')
  print('Requeued',len(jobs),'exact revisions for separate local comparison')
 finally:db.close()
if __name__=='__main__':main()
