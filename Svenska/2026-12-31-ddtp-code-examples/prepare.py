import json,textwrap,hashlib
from pathlib import Path
from ddtp_send_parallel import validate
from ddtp_advisory_triage import triage
from ddtp_structure_gate import structure_issues
from ddtp_surface_language import issues
from ddtp_queue_correct_worker import sha
p=Path(__file__).resolve().parent
reviews={
 'r-cran-future':('013','Enhetlig parallell och distribuerad bearbetning i R',[
  """Paketet tillhandahåller ett lättviktigt och enhetligt Future-API för sekventiell och parallell bearbetning av R-uttryck med futures. Det enklaste sättet att utvärdera ett uttryck parallellt är att använda `x %<-% { expression }` med `plan(multisession)`. Paketet implementerar sekventiella futures samt multicore-, multisession- och klusterfutures. Med dem kan R-uttryck utvärderas på den lokala datorn, parallellt på flera lokala datorer eller distribuerat på både lokala och fjärranslutna datorer. Tillägg till paketet implementerar fler bakändar för att bearbeta futures via schemaläggare för beräkningskluster med mera. Tack vare det enhetliga gränssnittet behöver ingen kod ändras för att byta från sekventiell körning lokalt till exempelvis distribuerad bearbetning på ett fjärranslutet beräkningskluster. En annan styrka är att globala variabler och funktioner identifieras och exporteras automatiskt vid behov, vilket gör det enkelt att anpassa befintlig kod till futures.""" ]),
 'libsyntax-keyword-junction-perl':('040','Jämförelser med flera värden',[
  """Syntax::Keyword::Junction är en lättviktsmodul som tillhandahåller Junction-operatorer. De vanligaste är "any" och "all".""",
  """Inspirerad av designdokumentationen för Perl 6,\n<https://web.archive.org/web/20230922160729/https://raku.org/archive/doc\n/design/exe/E06.html#The%20Wonderful%20World%20of%20Junctions>.""" ]),
 'libcatalyst-view-tt-perl':('022','Mallvyklass för Catalyst',[
  """Catalyst::View::TT är Catalyst-vyklassen för verktygslådan Template. Programmets underklass bör ärva från denna klass. Insticksprogrammet renderar mallen som anges i $c->stash->{template} eller $c->request->match. Mallvariablerna hämtas från $c->stash och kompletteras med mallvariabeln base, som sätts till Catalysts $c->req->base, mallvariabeln c, som sätts till Catalysts $c, och mallvariabeln name, som sätts till Catalysts $c->config->{name}. Utdata lagras i $c->response->output.""" ]),
 'raintpl':('025','Enkel och snabb mallmotor för PHP',[
  """RainTPL är en enkel mallmotor för PHP som hjälper formgivare och utvecklare att samarbeta. Den läser in HTML-mallar för att skilja presentationen från logiken.""",
  """Funktioner\n---------""",
  """   - Enkel för formgivare, bara 10 taggar, {$variable}, {#constant#},\n     {include}, {loop}, {if}, { comment }, {noparse}, {function}\n   - Enkel för utvecklare, 5 metoder för att läsa in och rita mallar.\n   - Kraftfull, modifierare och operationer på variabler\n   - Utbyggbar, läs in insticksprogram och registrera nya taggar\n   - Säker, sandlåda med svartlista.""" ]),
}
def wrap(s):
 return textwrap.fill(s,79,initial_indent=' ',subsequent_indent=' ',break_long_words=False,break_on_hyphens=False)
rows=[]
for name,(number,short,paras) in reviews.items():
 meta=next(r for r in json.loads((p.parent/f'DDTP-review-workbench-local-{number}.json').read_text()) if r['package']==name)
 assert sha(meta['original_short'],meta['original_long'])==meta['source_sha256']
 assert len(meta['original_long'].split('\n .\n'))==len(paras)
 row={k:meta[k] for k in ('package','description_id','description_md5','popcon_rank','original_short','original_long','source_sha256')}
 blocks=[]
 for para in paras:
  if '\n' in para:
   blocks.append('\n'.join(' '+line for line in para.splitlines()))
  else:blocks.append(wrap(para))
 row.update(candidate_short=short,candidate_long='\n .\n'.join(blocks),
            language_checked=True,live_source_checked=True,second_pass_checked=False,approved=False,submitted=False)
 validate(row)
 print(name,'structure',structure_issues(row['original_long'],row['candidate_long']),
       'triage',triage(row)['issues'],'surface',issues(row))
 rows.append(row)
(p/'draft.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
