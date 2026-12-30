#!/usr/bin/env python3
"""Compare ranked drafts with the complete English descriptions."""
import json,re,textwrap
from pathlib import Path
from ddtp_queue_correct_worker import sha
from ddtp_send_parallel import validate
from ddtp_structure_gate import structure_issues
from ddtp_surface_language import issues
from ddtp_autonomous_intake import write_json
root=Path(__file__).resolve().parent
T={
'fonts-sil-gentiumplus':('Typsnittsfamilj för många språk med latinsk, kyrillisk och grekisk skrift',[
'Gentium ("som tillhör folken" på latin) är en Unicode-baserad typsnittsfamilj utformad för att göra det möjligt för de många olika folkgrupper världen över som använder latinsk skrift att framställa läsbara publikationer av hög kvalitet. Utformningen ska ge hög läsbarhet, vara förhållandevis kompakt och tilltalande för ögat. Gentium har vunnit ett "Certificate of Excellence in Typeface Design" i två stora internationella typsnittstävlingar, bukva:raz! (2001) och TDC2003 (2003). Gentium Plus bygger på denna ursprungliga formgivning.',
'Målet är att tillhandahålla en enda Unicode-baserad typsnittsfamilj med ett omfattande urval av glyfer för nästan alla skriftsystem som bygger på latinsk eller kyrillisk skrift, oavsett om de används för fonetiska eller ortografiska ändamål, samt ett grekiskt typsnitt som passar ihop med dem. Det finns också stöd för andra tecken och symboler som är användbara för språkforskare. Typsnittet använder modern typsnittsteknik för att hantera komplex typografi, exempelvis optimal placering av godtyckliga kombinationer av banglyfer och diakritiska tecken.',
'Denna utgåva innehåller åtta typsnitt ur familjen, fördelade på två familjer, däribland den något kraftigare familjen Book:\n  * Gentium Plus Regular\n  * Gentium Plus Bold\n  * Gentium Plus Italic\n  * Gentium Plus Bold Italic',
'  * Gentium Book Plus Regular\n  * Gentium Book Plus Bold\n  * Gentium Book Plus Italic\n  * Gentium Book Plus Bold Italic',
'Dessa finns också som webbtypsnitt med HTML/CSS-exempel.',
'Alla typsnittskällor finns offentligt på https://github.com/silnrsi/font-gentium. Byggning, testning och utgivning sker med ett öppet arbetsflöde.']),
'libarchive-dev':('Bibliotek för arkiv och komprimering i flera format – utvecklingsfiler',[
'Biblioteket libarchive erbjuder ett flexibelt gränssnitt för att läsa och skriva arkiv i olika format, exempelvis tar och cpio. Det stöder också läsning och skrivning av arkiv som komprimerats med olika komprimeringsfilter, såsom gzip och bzip2. Biblioteket är strömorienterat. Läsare går igenom arkivet sekventiellt och skrivare lägger till poster sekventiellt.',
'Format som stöds är:\n  * tar (läsning och skrivning, inklusive GNU-tillägg)\n  * pax (läsning och skrivning, inklusive GNU- och star-tillägg)\n  * cpio (läsning och skrivning, inklusive varianterna odc och newc)\n  * iso9660 (läsning och skrivning, inklusive Joliet- och Rockridge-tillägg, med vissa begränsningar)\n  * zip (endast läsning, med vissa begränsningar, använder zlib)\n  * mtree (läsning och skrivning)\n  * shar (endast skrivning)\n  * ar (läsning och skrivning, inklusive BSD- och GNU/SysV-varianterna)\n  * empty (endast läsning, observera att inget annat format accepterar en tom fil)\n  * raw (endast läsning)\n  * xar (endast läsning)\n  * rar (endast läsning, med vissa begränsningar)\n  * 7zip (läsning och skrivning, med vissa begränsningar)',
'Filter som stöds är:\n  * gzip (läsning och skrivning, använder zlib)\n  * bzip2 (läsning och skrivning, använder bzlib)\n  * compress (läsning och skrivning, använder en intern implementation)\n  * uudecode (endast läsning)\n  * separata komprimeringsverktyg för kommandoraden med automatisk identifiering via fasta signaturer\n  * xz och lzma (läsning och skrivning med liblzma)\n  * zstandard (läsning och skrivning med libzstd)',
'Detta paket innehåller de filer som behövs för utveckling med libarchive.']),
'python3-rjsmin':('JavaScript-minifierare skriven i Python – Python 3.x',[
'rJSmin är en JavaScript-minifierare skriven i Python. Den bygger på semantiken i jsmin.c av Douglas Crockford.',
'Modulen är en ny implementation med fokus på hastighet, så att den kan användas vid körning i stället för i ett förbehandlingssteg. Den ger vanligtvis samma resultat som ursprungliga jsmin.c. Följande skillnader finns:\n  - ingen felkontroll finns. Oavslutade sträng-, reguljäruttrycks- och kommentarliteraler behandlas som vanlig JavaScript-kod och minifieras som sådan.\n  - Kontrolltecken i strängar och reguljära uttryck lämnas orörda. De omvandlas varken till blanksteg eller till CR.\n  - Radbrytningar är inte tillåtna i strängar och reguljära uttryck, med undantag för radfortsättningar i strängar (ECMA-5).\n  - "return /regex/" identifieras korrekt.\n  - Radslut efter reguljära uttryck hanteras mer ändamålsenligt.\n  - Sekvenserna "+ +" och "- -" slås inte ihop till "++" eller "--".\n  - Radbrytningar före !-operatorer tas bort på ett bättre sätt.\n  - Kommentarer som börjar med utropstecken (!) kan behållas om så önskas.\n  - rJSmin hanterar inte strömmar, utan bara fullständiga strängar. Modulen tillhandahåller dock ett strömliknande gränssnitt.',
'Eftersom större delen av logiken hanteras av motorn för reguljära uttryck är den mycket snabbare än Baruch Evens ursprungliga Python-portning av jsmin.c. Hastighetsfaktorn varierar mellan ungefär 6 och 55 beroende på indata och Python-version. Den blir snabbare ju mer komprimerade indata redan är. Jämfört med Dave St.Germains hastighetsoptimerade Python-portning är vinsten mindre dramatisk men ligger ändå mellan 3 och 50 för stora indata. Se filen docs/BENCHMARKS för detaljer.',
'Detta paket innehåller modulen för Python 3.x.'])
}
# Match the source paragraph boundaries.
short, parts=T['libarchive-dev']
a,b=parts[1].split("\n",1)
c,d=parts[2].split("\n",1)
T['libarchive-dev']=(short,[parts[0],a,b,c,d,parts[3]])
short, parts=T['python3-rjsmin']
intro, bullets=parts[1].split("\n",1)
T['python3-rjsmin']=(short,[parts[0],intro,bullets,*parts[2:]])
short, parts=T['fonts-sil-gentiumplus']
parts[-1]='De fullständiga typsnittskällorna finns offentligt på\nhttps://github.com/silnrsi/font-gentium\nByggning, testning och utgivning sker med ett öppet arbetsflöde.'
T['fonts-sil-gentiumplus']=(short,parts)
def formatted(parts):
 out=[]
 for p in parts:
  lines=[]
  for line in p.splitlines():
   m=re.match(r'  ([*+-]) (.*)',line)
   if m:
    lines.append(textwrap.fill(m[2],77,initial_indent='  '+m[1]+' ',subsequent_indent='    ',break_on_hyphens=False))
   else:lines.append(textwrap.fill(line,75,initial_indent=' ',subsequent_indent=' ',break_on_hyphens=False))
  out.append('\n'.join(lines))
 return '\n .\n'.join(out)
rows=[]
for r in json.loads((root/'DDTP-ranked-draft-review-input-027.json').read_text()):
 n=r['package']
 if n not in T:continue
 short,paras=T[n];long=formatted(paras)
 row={k:r[k] for k in ('package','popcon_rank','description_md5','description_id','original_short','original_long','source_sha256')}
 row.update(candidate_short=short,candidate_long=long,language_checked=True,second_pass_checked=True,
  live_source_checked=True,review_stage='yeager_local',advisory_only=True,
  review_note='Compared source paragraphs, lists, technical names and package functions; corrected Swedish wording.')
 validate(row)
 assert sha(row['original_short'],row['original_long'])==row['source_sha256']
 assert not structure_issues(row['original_long'],long),(n,structure_issues(row['original_long'],long))
 assert not issues(row),(n,issues(row))
 rows.append(row)
write_json(root/'DDTP-ranked-curated-030.json',rows)
print('Curated',len(rows))
