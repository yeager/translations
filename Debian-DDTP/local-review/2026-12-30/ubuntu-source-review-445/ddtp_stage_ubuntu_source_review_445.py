#!/usr/bin/env python3
"""Compare ranked game, media and data descriptions with Debian sources."""
import fcntl,json,time,textwrap
import ddtp_workbench_semantic_stage as s
from ddtp_queue_correct_worker import candidate_sha
from ddtp_send_parallel import validate
from ddtp_structure_gate import structure_issues
from ddtp_advisory_triage import triage

def wrap(p):return textwrap.fill(p,79,initial_indent=' ',subsequent_indent=' ',break_long_words=False,break_on_hyphens=False)
def paras(*p):return '\n .\n'.join(map(wrap,p))
def bullets(lines,marker='-'):
 return '\n'.join(textwrap.fill(p,79,initial_indent='  '+marker+' ',subsequent_indent='    ',
           break_long_words=False,break_on_hyphens=False) for p in lines)
REVIEW={
 'bzflag-server':('Tankstridsspel i 3D i förstapersonsperspektiv – server',
  wrap('bzfs är servern för BZFlag och måste vara igång för att spelet ska fungera. Den kan köras på valfritt system i nätverket, även på en spelares system eller ett system utan grafik. Installera det här paketet om du vill:')+'\n'+bullets([
   'spela på egen hand',
   'spela med en liten grupp personer på ett privat nätverk',
   'tillhandahålla en server så att vem som helst på internet kan spela med dig'])),
 'hamradio-files':('Listor över anropssignaler och prefix för amatörradio',
  wrap('Anropssignaler för amatörradio börjar med prefix som anger vilket land som utfärdade licensen. Landsfilerna listar dessa prefix tillsammans med undantag för användning i loggprogram. Databasfilerna från Super Check Partial innehåller en lista över anropssignaler som används av aktiva tävlingsoperatörer.')+
  '\n .\n'+wrap('Filer som ingår:')+'\n'+bullets([
   'cty.csv, cty.dat (”bigcty” från country-files.com)',
   'MASTER.SCP (från supercheckpartial.com)',
   'WAG_call_history.txt (från www.dk9tn.de/downloads.php)'],'*')),
 'python3-lxml-html-clean':('HTML-rensare baserad på en blocklista',
  paras('Projektet ingick ursprungligen i lxml. Eftersom HTML-rensaren bygger på en blocklista har många rapporter om möjliga säkerhetssårbarheter lämnats för lxml, vilket gör projektet problematiskt i säkerhetskänsliga miljöer.',
        'Därför distribueras det som ett separat projekt.')),
 'python3-pychromecast':('Bibliotek för kommunikation med Google Chromecast (Python 3)',
  wrap('Det här biblioteket gör det enkelt att kommunicera med en Chromecast-enhet med Python.')+
  '\n .\n'+wrap('Det stöder för närvarande:')+'\n .\n'+bullets([
   'Automatisk identifiering av anslutna Chromecasts i nätverket',
   'Start av standardmottagaren för media och uppspelning av valfritt medieinnehåll från nätet',
   'Styrning av den pågående medieuppspelningen',
   'Implementering av Google Chromecast API v2',
   'Kommunikation med appar via kanaler',
   'Enkel utökning för stöd till namnrymder som ännu inte stöds'])+
  '\n .\n'+wrap('Det här paketet innehåller Python 3-versionen av pychromecast')),
}
def main():
 with (s.ROOT/'.ddtp-workbench-stage.lock').open('a') as lock:
  fcntl.flock(lock,fcntl.LOCK_EX)
  existing={r['package'] for r in json.loads(s.EVIDENCE.read_text())}
  sources={r['package']:r for r in json.loads((s.ROOT/'DDTP-ubuntu-source-review-445.json').read_text())}
  jobs=[]
  for name,(short,long) in REVIEW.items():
   if name in existing:continue
   raw=sources[name]
   row={k:raw[k] for k in ('package','popcon_rank','description_id','description_md5','source_sha256','original_short','original_long')}
   row.update(candidate_short=short,candidate_long=long,language_checked=True,live_source_checked=True,second_pass_checked=False)
   try:validate(row)
   except ValueError as exc:
    print(name,'held',exc,flush=True);continue
   issues=structure_issues(row['original_long'],long)+triage(row)['issues']
   if issues:
    print(name,'held',issues,flush=True);continue
   row.update(draft_variant='ubuntu',ubuntu_sources=raw['ubuntu_sources'])
   entry=dict(package=name,source_sha256=row['source_sha256'],candidate_sha256=candidate_sha(row),
    item=row,status='compared',protocol='local-assistant-source-v1',
    manual_note='Compared source paragraphs, lists and identifiers with cached Debian descriptions.',
    compared_at=time.time(),timestamp=time.time())
   jobs.append((row,entry))
  if jobs:
   s.stage(jobs)
   for _,entry in jobs:s.append(entry)
  print('Source-compared candidates',len(jobs),flush=True)
if __name__=='__main__':main()
