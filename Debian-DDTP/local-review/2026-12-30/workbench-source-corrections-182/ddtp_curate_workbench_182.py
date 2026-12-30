#!/usr/bin/env python3
"""Source-compared Swedish corrections for flagged workbench drafts."""
import json,textwrap
from pathlib import Path
from ddtp_autonomous_intake import write_json
from ddtp_queue_correct_worker import sha,candidate_sha
from ddtp_send_parallel import validate
from ddtp_structure_gate import structure_issues
from ddtp_surface_language import issues
from ddtp_content_scope import requires_scope_review
from ddtp_local_translate import RISK
ROOT=Path(__file__).resolve().parent
TEXT={
'wtype':('Verktyg för tangentbordsinmatning i Wayland',[
'wtype är motsvarigheten till xdotool för Wayland. Det fungerar bara med Wayland-kompositörer som stöder protokollet för virtuella tangentbord. Det gör det möjligt att programmatiskt eller manuellt simulera tangentbordsinmatning.']),
'firefox-esr-l10n-lv':('Lettiskt språkpaket för Firefox ESR',[
'Firefox ESR är en kraftfull, utbyggbar webbläsare med stöd för modern teknik för webbapplikationer.',
'Detta paket innehåller lokaliseringen av Firefox ESR till lettiska.']),
'nsd':('Auktoritativ DNS-namnserver',[
'NLnet Labs Name Server Daemon (NSD) är en auktoritativ DNS-namnserver. Den har utvecklats för drift i miljöer där hastighet, tillförlitlighet, stabilitet och säkerhet är av stor vikt.',
'Stöd för XDP är aktiverat på alla arkitekturer utom alpha, hppa, hurd-amd64, hurd-i386, m68k, mips64el och sh4. De stödda arkitekturerna omfattar amd64, arm64, armel, armhf, i386, ppc64el, riscv64 och s390x.',
'Paketet tillhandahåller servern och tillhörande konfigurationsfiler.']),
'python3-findpython':('Verktyg för att hitta Python-versioner på systemet',[
'Detta verktyg hittar Python-versioner på systemet. Det är en omskrivning av projektet pythonfinder. Det förenklar kodstrukturen samtidigt som de flesta av de ursprungliga funktionerna bevaras.',
'Detta paket behövs av verktyget pdm.']),
'libaquamarine15':('Lättviktsbibliotek för rendering i Linux (binärfiler)',[
'Aquamarine är ett mycket lätt renderingsbibliotek för Linux. Det tillhandahåller grundläggande abstraktioner för att ett program ska kunna rendera i en Wayland-session (i ett fönster) eller i en inbyggd DRM-session.',
'Det är oberoende av renderingsgränssnittet (Vulkan/OpenGL) och utformat för att vara litet och effektivt med hög prestanda.',
'Aquamarine tillhandahåller inga bindningar för andra språk. Det är endast för C++.',
'Detta paket innehåller binärerna för biblioteket aquamarine.']),
'r-cran-pander':('GNU R-verktyg för att skriva Pandoc-dokument',[
'Paketet innehåller funktioner som fångar alla meddelanden, standardutmatning och annan användbar information när R-kod utvärderas. Det innehåller också hjälpfunktioner som återger användarspecificerade textelement, till exempel rubriker, stycken, tabeller, bilder och listor, i Pandoc Markdown eller automatiskt omvandlar olika slags R-objekt till Markdown. Det kan även exportera eller konvertera de resulterande komplexa Pandoc-dokumenten till exempelvis HTML, PDF, docx eller odt. Denna rapporteringsfunktion stöds med brew-syntax eller med en anpassad referensklass som använder en smart cachelagringsbakände.']),
'r-cran-psychotools':('Verktyg för psykometrisk modellering',[
'Infrastruktur för psykometrisk modellering, såsom dataklasser för itemresponsdata och parade jämförelser, grundläggande funktioner för modellanpassning för Bradley–Terry-, Rasch- och parametriska logistiska IRT-modeller, generaliserade partiella kreditmodeller, skattningsskalor och multinomiala processträdmodeller. Här finns också funktioner för att extrahera olika parametertyper, såsom item, person, tröskel, diskriminering, gissning och övre asymptoter, samt enhetlig inferens, visualiseringar och olika datamängder för illustration. Paketet är avsett som en gemensam lättviktig och effektiv verktygslåda för psykometrisk modellering och som en gemensam byggsten för att anpassa psykometriska blandningsmodeller i paketet ”psychomix” och träd baserade på psykometriska modeller i paketet ”psychotree”.']),
'fonts-gfs-theokritos':('Dekorativt grekiskt teckensnitt',[
'I slutet av 1950-talet formgav och publicerade Yannis Kefallinos (1894–1958) tillsammans med Varlamos, Montesanto och Damianakis en utsökt bok med graverade illustrationer av antikens vita begravningskeramik i Attika.',
'Dess komplexa och rikt dekorerade form visar på estetiska formspråk som upptog honom i hans konstnärliga uttryck. Även om teckensnittet är opraktiskt för nutida textsättning är det fortfarande ett originellt rubrikteckensnitt och kan användas för anfanger. Verkstaden för bokformgivning vid konsthögskolan i Aten har nyligen omorganiserats under ledning av professor Leoni Vidali. I samarbete med henne har George D. Matthiopoulos formgett en digital version av detta historiska teckensnitt, som nu finns tillgängligt som GFS Theokritos.']),
}
def main():
 history=[json.loads(s) for s in (ROOT/'DDTP-workbench-semantic-results.jsonl').read_text().splitlines() if s.strip()]
 rows=[]
 for name,(short,paras) in TEXT.items():
  matches=[r for r in history if r.get('package')==name and r.get('item') and r.get('status') in ('needs_check','correction_needs_check')]
  prior=max(matches,key=lambda r:r['timestamp']);old=prior['item']
  assert old.get('live_source_checked') and sha(old['original_short'],old['original_long'])==old['source_sha256']
  assert not requires_scope_review(old['original_short'],old['original_long'])
  assert not RISK.search(old['original_short']+' '+old['original_long'])
  long='\n .\n'.join(textwrap.fill(p,79,initial_indent=' ',subsequent_indent=' ',break_long_words=False,break_on_hyphens=False) for p in paras)
  row=dict(old,candidate_short=short,candidate_long=long,review_stage='yeager_local',
   language_checked=True,live_source_checked=True,second_pass_checked=False,
   review_note='Assistant source comparison of terminology, meaning and source structure.')
  validate(row)
  assert not structure_issues(row['original_long'],long) and not issues(row),(name,issues(row))
  assert candidate_sha(row)!=candidate_sha(old)
  rows.append(row)
 dest=ROOT/'DDTP-ranked-curated-182.json'
 if dest.exists():raise FileExistsError(dest)
 write_json(dest,rows)
 print('Source-compared corrections:',len(rows))
if __name__=='__main__':main()
