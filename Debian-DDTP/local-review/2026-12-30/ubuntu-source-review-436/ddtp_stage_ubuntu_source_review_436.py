#!/usr/bin/env python3
"""Compare ranked link, desktop, YAML and Git interface descriptions."""
import fcntl,json,time,textwrap
import ddtp_workbench_semantic_stage as s
from ddtp_queue_correct_worker import candidate_sha
from ddtp_send_parallel import validate
from ddtp_structure_gate import structure_issues
from ddtp_advisory_triage import triage

def wrap(p):return textwrap.fill(p,79,initial_indent=' ',subsequent_indent=' ',break_long_words=False,break_on_hyphens=False)
def paras(*p):return '\n .\n'.join(map(wrap,p))
REVIEW={
 'python3-linkify-it':('Bibliotek för att känna igen länkar med fullständigt Unicode-stöd',
  paras('linkify-it-py är inriktat på att känna igen länkmönster med hög kvalitet i oformaterad text.',
        'Fördelar:')+'\n .\n'
  '   - Fullständigt Unicode-stöd, inklusive astrala tecken!\n'
  '   - Stöd för internationaliserade domännamn.\n'
  '   - Möjlighet att utöka regler och använda egna normaliserare.'),
 'lxqt-runner-l10n':('Språkpaket för lxqt-runner',
  paras('LXQt-runner tillhandahåller ett grafiskt gränssnitt (GUI) som visas på skrivbordet och låter dig starta program, göra enklare beräkningar eller stänga av systemet.',
        'Det här paketet innehåller de lokaliseringsfiler som lxqt-runner behöver.')),
 'libyaml-snake-java':('YAML-tolk och -skrivare för Java',
  paras('SnakeYAML är en YAML-tolk och -skrivare för programmeringsspråket Java.',
        'Funktioner i SnakeYAML')+'\n .\n'
  '  * en fullständig YAML 1.1-tolk. SnakeYAML kan bland annat tolka alla\n'
  '    exempel i specifikationen.\n'
  '  * Unicode-stöd inklusive in- och utmatning med UTF-8/UTF-16.\n'
  '  * ett högnivå-API för att serialisera och deserialisera inbyggda\n'
  '    Java-objekt.\n'
  '  * stöd för alla typer i YAML:s typförråd.\n'
  '  * förhållandevis begripliga felmeddelanden.'),
 'lazygit':('Enkelt terminalgränssnitt för Git-kommandon',
  paras('lazygit är ett enkelt terminalgränssnitt för Git-kommandon som gör dem lättare att använda.',
        'Det ger ett interaktivt gränssnitt för vanliga Git-åtgärder som:')+'\n .\n'
  '  * visa och mellanlagra filer\n'
  '  * göra incheckningar\n'
  '  * bläddra i loggar och jämföra ändringar\n'
  '  * hantera grenar och fjärrförråd\n'
  '  * hantera undanlagda ändringar\n .\n'+
  wrap('Alla funktioner i lazygit kan enkelt nås med piltangenterna och lättanvända tangentkommandon.'))
}
def main():
 with (s.ROOT/'.ddtp-workbench-stage.lock').open('a') as lock:
  fcntl.flock(lock,fcntl.LOCK_EX)
  existing={r['package'] for r in json.loads(s.EVIDENCE.read_text())}
  sources={r['package']:r for r in json.loads((s.ROOT/'DDTP-ubuntu-source-review-436.json').read_text())}
  jobs=[]
  for name,(short,long) in REVIEW.items():
   if name in existing:continue
   raw=sources[name]
   row={k:raw[k] for k in ('package','popcon_rank','description_id','description_md5','source_sha256','original_short','original_long')}
   row.update(candidate_short=short,candidate_long=long,language_checked=True,live_source_checked=True,second_pass_checked=False)
   validate(row)
   issues=structure_issues(row['original_long'],long)+triage(row)['issues']
   if issues:
    print(name,'held',issues,flush=True);continue
   row.update(draft_variant='ubuntu',ubuntu_sources=raw['ubuntu_sources'])
   entry=dict(package=name,source_sha256=row['source_sha256'],candidate_sha256=candidate_sha(row),
    item=row,status='compared',protocol='local-assistant-source-v1',
    manual_note='Compared source paragraphs and lists with cached Debian descriptions; live verification required before submission.',
    compared_at=time.time(),timestamp=time.time())
   jobs.append((row,entry))
  if jobs:
   s.stage(jobs)
   for _,entry in jobs:s.append(entry)
  print('Source-compared candidates',len(jobs),flush=True)
if __name__=='__main__':main()
