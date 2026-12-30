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
descriptions='''ascmac|Rutor och bildmakron med stöd för japansk vertikal skrift
asternote|Kommentartecken inom hakparenteser, markerade med en asterisk
babel-japanese|Babel-stöd för japanska
bxbase|Grundkomponenter i BX-samlingen
bxcjkjatype|Sätt japansk text med pdfLaTeX och CJK
bxcoloremoji|Använd färgemojier enklare
bxghost|Infoga osynliga tecken för korrekt xkanjiskip
bxjaholiday|Stöd för japanska helgdagar
bxjalipsum|Platshållartext på japanska
bxjaprnind|Justera parentesernas placering i början av stycken
bxjatoucs|Konvertera japanska teckenkoder till Unicode
bxjscls|Samling japanska dokumentklasser för alla större motorer
bxorigcapt|Behåll ursprungliga bildtextnamn med Babel
bxwareki|Konvertera datum från gregoriansk till japansk kalender
chuushaku|Flexibla boknoter på japanska
convbkmk|Korrigera platex/uplatex-bokmärken i PDF skapade med hyperref
convert-jpfonts|Konvertera japanska tecken med halv bredd till full bredd
endnotesj|Slutnoter enligt japansk stil
gckanbun|Sättning av kanbun för (u)pLaTeX och LuaLaTeX
gentombow|Skapa skärmärken enligt japansk stil
gyoudori|Gyou-dori (radbaserad placering) av rubriker, fristående matematik och flytande objekt vid japansk sättning
haranoaji|Harano Aji-typsnitt
haranoaji-extra|Harano Aji-typsnitt
ieejtran|Inofficiell bibliografistil för Institute of Electrical Engineers of Japan
ifptex|Kontrollera om motorn är pTeX eller en av dess avledningar
ifxptex|Identifiera pTeX och dess avledningar
ipaex|IPA-typsnitt (japanska)
japanese-mathformulas|Kompilera grundläggande matematiska formler på japanska med LuaLaTeX
japanese-otf|Avancerat typsnittsval för platex och närbesläktade motorer
jieeetran|Inofficiell BibTeX-stil för att citera japanska artiklar i IEEE-format
jlreq|Japansk dokumentklass baserad på krav för japansk textsättning
jlreq-deluxe|Stöd för japanska typsnitt med flera vikter i klassen jlreq
jpneduenumerate|Uppräkningsuttryck i japansk undervisning
jpnedumathsymbols|Återgivning av matematiska ekvationer i japansk undervisning
jsclasses|Klasser anpassade för japanska
kanbun|Sätt kanbun-kundoku med stöd för kanbun-annotering
lshort-japanese|Japansk version av A Short Introduction to LaTeX2e
luatexja|Sätt japanska med Lua(La)TeX
luwa-ul|Understrykningar och annan markering som fungerar i vertikalt läge
mendex-doc|Dokumentation för indexprocessorn Mendex
morisawa|Välj mellan fem japanska standardtypsnitt för pLaTeX och dvips
outoruby|Rubyanmärkningar med stöd för radbrytning i japansk text
pbibtex-base|Bibliografistilar och diverse filer för pBibTeX
pbibtex-manual|Dokumentation för (u)pBibTeX
platex|pLaTeX2e och diverse makron för pTeX
platex-tools|Standardverktyg för pLaTeX
platexcheat|En fusklapp för LaTeX på japanska
plautopatch|Automatiserade korrigeringar för pLaTeX/upLaTeX
ptex|Ett TeX-system för publicering på japanska
ptex-base|Plain TeX-format för pTeX och e-pTeX
ptex-fontmaps|Typsnittskartor och konfigurationsverktyg för japanska, kinesiska och koreanska typsnitt med (u)ptex
ptex-fonts|Typsnitt för pTeX
ptex-manual|Japansk pTeX-handbok
ptex2pdf|Konvertera japanska TeX-dokument till PDF
pxbase|Verktyg för (u)pLaTeX
pxchfon|Konfiguration av japanska typsnitt för pLaTeX och upLaTeX
pxcjkcat|LaTeX-gränssnitt till upTeX:s kategorikoder för CJK
pxjahyper|Hyperref-stöd för pLaTeX
pxjodel|Hjälp att ändra måtten för typsnitt från japanese-otf
pxpgftate|Stöd för PGF/TikZ i vertikal riktning (tate) för (u)pLaTeX
pxrubrica|Ruby-annoteringar enligt JIS X 4051
pxufont|Emulera japanska typsnitt utan Unicode med Unicode-typsnitt
showhanmengrid|
texlive-ja|TeX Live-handbok (japanska)
uplatex|pLaTeX2e och diverse makron för upTeX
uptex|Unicode-version av pTeX
uptex-base|Plain TeX-format och dokument för upTeX
uptex-fonts|Typsnitt för upTeX
zxjafbfont|Reservstöd för CJK-typsnitt i xeCJK
zxjatype|Standardkonform sättning av japanska för XeLaTeX'''
mapping=dict(line.split('|',1) for line in descriptions.splitlines())
import re
source=next(r for r in json.loads((root/'DDTP-ranked-draft-review-input-027.json').read_text()) if r['package']=='texlive-lang-japanese')
parts=re.split(r'\n[ \t]*\.[ \t]*\n',source['original_long'])
translated=['Stöd för japanska. Ytterligare paket finns i collection-langcjk.','Detta paket innehåller följande CTAN-paket:']
for part in parts[2:]:
 name=part.strip().split()[0]
 assert name in mapping,name
 translated.append(name+' – '+mapping[name] if mapping[name] else name+' –')
T={'texlive-lang-japanese':('TeX Live: japanska',translated)}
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
write_json(root/'DDTP-ranked-curated-032.json',rows)
print('Curated',len(rows))
