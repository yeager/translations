#!/usr/bin/env python3
"""Compare accessibility, terminal, scheduling and editor descriptions."""
import fcntl,json,time,textwrap
import ddtp_workbench_semantic_stage as s
from ddtp_queue_correct_worker import candidate_sha
from ddtp_send_parallel import validate
from ddtp_structure_gate import structure_issues
from ddtp_advisory_triage import triage

def wrap(p):return textwrap.fill(p,79,initial_indent=' ',subsequent_indent=' ',break_long_words=False,break_on_hyphens=False)
def paras(*p):return '\n .\n'.join(map(wrap,p))
def bullets(lines):
 return '\n'.join(textwrap.fill(p,79,initial_indent='  * ',subsequent_indent='    ',
           break_long_words=False,break_on_hyphens=False) for p in lines)
REVIEW={
 'libslang2-dev':('Programmeringsbiblioteket S-Lang, utvecklingsversion',
  wrap('S-Lang är ett bibliotek för C-programmerare med rutiner för snabb utveckling av avancerade, användarvänliga program för flera plattformar.')+
  '\n .\n'+wrap('Biblioteket S-Lang omfattar följande:')+'\n'+bullets([
   'Lågnivårutiner för tty-inmatning som läser ett tecken åt gången.',
   'Tangentmappningsrutiner för att definiera tangenter och hantera flera tangentmappningar.',
   'Ett högnivågränssnitt för tangenthantering (SLkp) som hanterar funktions- och piltangenter.',
   'Mycket effektiva högnivårutiner för skärmhantering i både monokroma terminaler och färgterminaler (SLsmg).',
   'Terminaloberoende lågnivårutiner för att hantera terminalens visning (SLtt).',
   'Rutiner för att läsa en enskild inmatningsrad med stöd för redigering och återkallning av rader (SLrline).',
   'Sökrutiner för både vanliga sökningar och sökningar med reguljära uttryck (SLsearch).',
   'En inbäddad stackbaserad språktolk med C-liknande syntax.'])),
 'lxqt-admin':('Administrationsverktyg för LXQt',
  wrap('Administrationsverktygen för LXQt omfattar för närvarande:')+'\n'+
  '  * lxqt-admin-time\n  * lxqt-admin-user\n .\n'+wrap('Det här paketet innehåller administrationsverktygen för LXQt.')),
 'libtime-period-perl':('Perl-bibliotek för att testa om en tid ligger i en viss period',
  wrap('Biblioteket Time::Period tillhandahåller en funktion som anger om en viss tid infaller inom en angiven tidsperiod. Syntaxen för att ange tidsperioder låter dig testa villkor som ”måndag till fredag kl. 9 till 17”, ”den andra tisdagen i månaden”, ”mellan kl. 4 på eftermiddagen och en kvart över fyra”, ”under första halvan av varje minut” och ”i januari 1998”.')),
 'hx':('Helix – modal textredigerare för kommandoraden (CLI)',
  wrap('Helix (hx) är en textredigerare med ett modalt användargränssnitt. Målet är att vara effektivare än Vim och Neovim genom att bygga in ett urval moderna funktioner i kärnan och utelämna ett insticksmodulssystem.')+'\n .\n'+wrap('Funktioner:')+'\n'+bullets([
   'Modal redigering som i Vim',
   'Flera markeringar, inspirerade av Kakoune',
   'Inbyggt stöd för språkservrar (LSP)',
   'Smart, stegvis syntaxmarkering och kodredigering via tree-sitter'])),
}
def main():
 with (s.ROOT/'.ddtp-workbench-stage.lock').open('a') as lock:
  fcntl.flock(lock,fcntl.LOCK_EX)
  existing={r['package'] for r in json.loads(s.EVIDENCE.read_text())}
  sources={r['package']:r for r in json.loads((s.ROOT/'DDTP-ubuntu-source-review-443.json').read_text())}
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
    manual_note='Compared source paragraphs, examples and technical identifiers with cached Debian descriptions.',
    compared_at=time.time(),timestamp=time.time())
   jobs.append((row,entry))
  if jobs:
   s.stage(jobs)
   for _,entry in jobs:s.append(entry)
  print('Source-compared candidates',len(jobs),flush=True)
if __name__=='__main__':main()
