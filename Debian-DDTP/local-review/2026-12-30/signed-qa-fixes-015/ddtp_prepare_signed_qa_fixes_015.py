#!/usr/bin/env python3
"""Prepare source-compared fixes for signed descriptions with structural errors."""
import hashlib,json,textwrap
from pathlib import Path
from ddtp_queue_correct_worker import sha,candidate_sha
from ddtp_autonomous_intake import write_json
from ddtp_send_parallel import validate
from ddtp_structure_gate import structure_issues
from ddtp_surface_language import issues
from ddtp_content_scope import requires_scope_review
from ddtp_local_translate import RISK
ROOT=Path(__file__).resolve().parent
TEXT={
 'libbz2-1.0':('Kvalitetsbibliotek för blocksorterande filkomprimering – körning',[
  'Detta paket innehåller libbzip2 som används av komprimeringsprogrammet bzip2.',
  'bzip2 är en fritt tillgänglig och patentfri datakompressor.',
  'bzip2 komprimerar filer med Burrows-Wheelers algoritm för blocksorterande textkomprimering och Huffmankodning. Komprimeringen är i allmänhet betydligt bättre än med mer konventionella kompressorer baserade på LZ77/LZ78 och närmar sig prestandan hos familjen statistiska PPM-kompressorer.',
  'Arkivformatet för bzip2 (.bz2) är inkompatibelt med formatet för dess föregångare bzip (.bz).']),
 'qml-module-org-kde-kirigami2':('Uppsättning QtQuick-komponenter för mobilt bruk',[
  'Kirigami är en uppsättning QtQuick-komponenter som för närvarande riktar sig till mobila enheter, både Plasma Mobile och Android, och i framtiden även till skrivbordet. Komponenterna på hög nivå gör det möjligt att skapa program som ser bra ut och fungerar bra på både mobila enheter och skrivbord samt följer Kirigamis riktlinjer för användargränssnitt. De riktar sig till alla som vill skapa ett program med QtQuick som huvudsakligt gränssnitt, särskilt för mobila plattformar, utan att lägga till många beroenden. De fungerar på bland annat Plasma Mobile, Linux på skrivbordet, Android och Windows.']),
 'gir1.2-gtksource-300':('GIR-filer för GTK+-komponenten för syntaxmarkering',[
  'libgedit-gtksourceview är ett bibliotek som utökar GtkTextView, GTK:s standardwidget för textredigering på flera rader. Biblioteket lägger till stöd för syntaxmarkering, ångra/gör om, inläsning och sparande av filer, sökning och ersättning, ett kompletteringssystem, utskrift, visning av radnummer och andra funktioner som är typiska för en källkodsredigerare.',
  'Detta paket innehåller information för GObject-introspektion.']),
 'php8.6-imagick':('Tillhandahåller ett gränssnitt till ImageMagick-biblioteket',[
  'Imagick är en inbyggd PHP-utökning för att skapa och ändra bilder med ImageMagick-API:t.']),
 'gcc-17':('GNU:s C-kompilator',[
  'Detta är GNU:s C-kompilator, en optimerande kompilator för C som är förhållandevis portabel.']),
}
def main():
 status=json.loads((ROOT/'DDTP-signed-qa-status.json').read_text())
 release=status['release_sha256']
 folder=ROOT/'.ddtp-signed-qa'/release
 out=[]
 for inv in sorted(folder.glob('DDTP-signed-qa-inventory-[0-9][0-9][0-9].json')):
  raw=inv.read_bytes()
  report=json.loads(inv.with_name(inv.stem+'-alla-granskningar.json').read_text())
  assert report['batch_sha256']==hashlib.sha256(raw).hexdigest()
  errors={r['package'] for r in report['rows'] if r.get('lint_errors')}
  for old in json.loads(raw):
   name=old['package']
   if name not in TEXT: continue
   assert name in errors
   assert sha(old['original_short'],old['original_long'])==old['source_sha256']
   assert not requires_scope_review(old['original_short'],old['original_long'])
   assert not RISK.search(old['original_short']+' '+old['original_long'])
   short,paras=TEXT[name]
   long='\n .\n'.join(textwrap.fill(p,75,initial_indent=' ',subsequent_indent=' ',break_long_words=False,break_on_hyphens=False) for p in paras)
   fixed=dict(old,candidate_short=short,candidate_long=long,signed_previous_sha256=candidate_sha(old),
    previous_sha256=candidate_sha(old),signed_inventory=inv.name,
    signed_inventory_sha256=hashlib.sha256(raw).hexdigest(),release_sha256=release,
    advisory_only=True,language_checked=True,second_pass_checked=False,
    review_note='Assistant compared English and Swedish and removed unrelated or duplicated text; restored source paragraph structure.')
   validate(fixed)
   assert not structure_issues(old['original_long'],long) and not issues(fixed)
   assert candidate_sha(fixed)!=candidate_sha(old)
   out.append(fixed)
 assert len(out)==len(TEXT)
 path=ROOT/'DDTP-signed-qa-fixes-015.json'
 if path.exists(): raise FileExistsError(path)
 write_json(path,out)
 print('Prepared',len(out),'source-compared corrections')
if __name__=='__main__':main()
