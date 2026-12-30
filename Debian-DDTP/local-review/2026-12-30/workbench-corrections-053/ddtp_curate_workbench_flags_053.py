#!/usr/bin/env python3
"""Correct the remaining unstaged flagged source comparisons."""
import json,textwrap
from pathlib import Path
from ddtp_queue_correct_worker import sha,candidate_sha
from ddtp_send_parallel import validate
from ddtp_structure_gate import structure_issues
from ddtp_surface_language import issues
from ddtp_autonomous_intake import write_json
from ddtp_content_scope import requires_scope_review
from ddtp_local_translate import RISK
ROOT=Path(__file__).resolve().parent
TEXT={
'fonts-texgyre':('OpenType-teckensnitt baserade på URW Fonts',[
'TeX Gyre-projektet följer projektet Latin Modern och syftar till att tillhandahålla en rik samling diakritiska tecken för att täcka så många latinskt baserade skriftsystem som möjligt.',
'Paketet tillhandahåller OpenType-varianten av dessa teckensnitt. För stöd för TeX- och Type 1-teckensnitt (PostScript), se paketet tex-gyre.',
'TeX Gyre-paketet består av sju teckensnittsfamiljer:',
'Teckensnittsfamiljen TeX Gyre Adventor bygger på URW Gothic L-familjen (formgiven av Herb Lubalin och Tom Carnase).',
'Teckensnittsfamiljen TeX Gyre Bonum bygger på URW Bookman L-familjen (formgiven av Alexander Phemister).',
'Teckensnittet TeX Gyre Chorus bygger på URW Chancery L Medium Italic (formgivet av Hermann Zapf (ITC Zapf Chancery(R), 1979)).',
'Familjen TeX Gyre Cursor bygger på URW Nimbus Mono L-familjen (formgiven av Howard G. (Bud) Kettler 1955 för IBM).',
'Teckensnittsfamiljen TeX Gyre Heros bygger på URW Nimbus Sans L (framtagen av Max Miedinger med Eduard Hoffmann).',
'Teckensnittsfamiljen TeX Gyre Pagella bygger på URW Palladio L-familjen (formgiven av Hermann Zapf).',
'Teckensnittsfamiljen TeX Gyre Schola bygger på URW Century Schoolbook L-familjen (formgiven av Morris Fuller Benton).',
'TeX Gyre Termes bygger på URW Nimbus Roman No9 L-familjen (formgiven av Stanley Morison tillsammans med Starling Burgess och Victor Lardent).',
'De fyra ingående standardvarianterna i varje familj har utökats kraftigt och innehåller nästan 1 200 glyfer vardera. Varje familj finns i formaten Adobe Type 1 och OpenType, och stöd för LaTeX med flera olika kodningar tillhandahålls. Vietnamesiska tecken lades till av Han The Thanh.']),
'libpam-ck-connector':('ConsoleKit PAM-modul',[
'ConsoleKit är en systemdemon som håller reda på vilka användare som är inloggade i systemet och hur de interagerar med datorn, till exempel vilket tangentbord och vilken mus de använder.',
'Detta paket tillhandahåller en PAM-modul som kan användas för konsolinloggningar. Grafiska inloggningshanterare bör kommunicera direkt med ConsoleKit.']),
'tokodon':('Modern Mastodon-klient',[
'Tokodon är en modern klient för Mastodon, Pleroma och Nextcloud Social, byggd med Kirigami-tekniken.',
'Tokodon låter dig kommunicera med gemenskapen i Fediverse.']),
}
def main():
 history=[json.loads(line) for line in (ROOT/'DDTP-workbench-semantic-results.jsonl').read_text().splitlines()]
 out=[]
 for name,(short,parts) in TEXT.items():
  old=max((r for r in history if r['package']==name and r.get('status')=='needs_check' and r.get('item')),key=lambda r:r['timestamp'])
  item=old['item']
  assert sha(item['original_short'],item['original_long'])==item['source_sha256']
  assert candidate_sha(item)==old['candidate_sha256']
  assert not requires_scope_review(item['original_short'],item['original_long'])
  assert not RISK.search(item['original_short']+' '+item['original_long'])
  long='\n .\n'.join(textwrap.fill(p,75,initial_indent=' ',subsequent_indent=' ',break_on_hyphens=False) for p in parts)
  row=dict(item,candidate_short=short,candidate_long=long,language_checked=True,second_pass_checked=True,
    live_source_checked=True,review_stage='yeager_local',advisory_only=True,
    review_note='Compared source meaning and proper names; corrected Swedish terminology and grammar.')
  validate(row)
  assert not structure_issues(item['original_long'],long),name
  assert not issues(row),(name,issues(row))
  out.append(row)
 write_json(ROOT/'DDTP-ranked-curated-053.json',out)
 print('Source-compared corrections:',len(out))
if __name__=='__main__':main()
