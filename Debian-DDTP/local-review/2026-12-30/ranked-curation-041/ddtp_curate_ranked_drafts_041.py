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
qt='Qt är ett plattformsoberoende ramverk för C++-program. En av Qts främsta egenskaper är dess omfattande uppsättning widgetar som tillhandahåller grundläggande grafisk funktionalitet.'
asciidoc='AsciiDoc är ett textformat för att skriva artiklar, böcker, handböcker och UNIX-manualsidor. AsciiDoc-filer kan med kommandot asciidoc konverteras till HTML (med eller utan stilmallar), DocBook (artiklar, böcker och referenssidor) och LinuxDoc. AsciiDoc kan också användas för att bygga och underhålla webbplatser.'
ascii2='Du skriver ett AsciiDoc-dokument på samma sätt som ett vanligt textdokument, utan taggar eller särskilda formatnotationer. AsciiDoc-filer är avsedda att direkt kunna visas, redigeras och skrivas ut eller konverteras till andra presentationsformat.'
faac='FAAC är en serie AAC-kodare och avkodare med LGPL-licens och utan externa beroenden, med en omsamplare och MP4-multiplexerare. Den är avsedd för mediepipelines med högt dataflöde och begränsade enheter där storlek, hastighet och kvalitet alla är viktiga.'
features='Viktiga funktioner\n .\n  - Kodekar: kodning och avkodning med MPEG-4 AAC-LC, HE-AAC v1 (SBR) och HE-AAC v2 (PS).\n  - Format: samplingsfrekvenser från 8 kHz till 96 kHz, mono upp till 7.1 flerkanalsljud.\n  - Hastighetskontroll: VBR, ABR och CBR.\n  - Inbyggda system: inga externa beroenden. Funktioner kan väljas vid kompilering för att hålla binärfilerna små.'
T={
'python3-rich-click':('Skapa snygga kommandoradsgränssnitt för Python 3',[
'Formatera clicks hjälptext med Rich.',
'  * Click är ett Python-paket för att skapa snygga kommandoradsgränssnitt.\n  * Rich är ett Python-bibliotek för rik text och snygg formatering i terminalen.',
'Syftet med rich-click är att ge snygg hjälptext från click, formaterad med rich, med minimalt behov av anpassning.',
'Funktioner\n  * Rik kommandoradsformatering av clicks hjälp- och felmeddelanden\n  * Snygga standardstilar, använd helt enkelt import rich_click as click\n  * Kommandoradsverktyg för att köra andras verktyg genom att lägga rich-click före kommandot\n  * Gruppera kommandon och alternativ i namngivna paneler\n  * Välformaterade felmeddelanden\n  * Ange enkelt egen sorteringsordning för alternativ och kommandon\n  * Omfattande anpassning av stil och beteende']),
'firefox-esr-l10n-ar':('Arabiskt språkpaket för Firefox ESR',[
'Firefox ESR är en kraftfull och utbyggbar webbläsare med stöd för modern webbteknik.',
'Detta paket innehåller den arabiska översättningen av Firefox ESR.']),
'libcoarrays-dev':('Bibliotek för samatriser i Fortran',[
'OpenCoArrays är ett projekt med öppen källkod som stöder funktionerna för parallell programmering med coarrays (CAF) i Fortran 2008-standarden och flera funktioner som föreslagits för Fortran 2015 i utkastet till den tekniska specifikationen [TS 18508] "Additional Parallel Features in Fortran".',
'Detta paket innehåller gemensamma utvecklingsfiler (huvudfiler och Fortran-moduler).']),
'libfelix-framework-java':('Felix Framework-delprojekt',[
'Delprojektet Felix Framework är en implementation av OSGi R4.2-specifikationen för kärnramverket.']),
'retroarch':('Enkelt gränssnitt för libretro-biblioteket',[
'RetroArch är ett plattformsoberoende gränssnitt för libretro-API:et med öppen källkod. Det kan användas som ett modulärt system med flera emulatorer, en spelmotor, en mediespelare och en teknisk 3D-demonstration. Dessa funktioner är tillgängliga via libretro-kärnor.',
'Det tillhandahåller fyra inbyggda gränssnitt, Ozone, GLUI, RGUI och XMB.']),
'g++-aarch64-linux-gnu':('GNU C++-kompilator för arm64-arkitekturen',[
'Detta är GNU:s C++-kompilator, en förhållandevis portabel optimerande kompilator för C++.',
'Detta är ett beroendepaket som tillhandahåller standardversionen av GNU:s C++-korskompilator för arm64-arkitekturen.']),
'libgeronimo-annotation-1.3-spec-java':('Apache Geronimo Common Annotations 1.3 API',[
'Apache Geronimo är en servermiljö med öppen källkod som kombinerar ledande projekt med öppen källkod för att skapa Java/OSGi-servermiljöer som uppfyller företagsutvecklares och systemadministratörers behov. Dess populäraste distribution är en fullständigt certifierad Java EE 6-applikationsserver.',
'Detta paket innehåller API:et Common Annotations 1.3 (klasserna javax.annotation.*).']),
'libqt5quickshapes5':('Qt 5 Quick Shapes-modul',[
qt,'Detta paket innehåller stödbiblioteket för Qt Quick Shapes.']),
'asciidoc-base':('Minimal version av asciidoc, olämplig för PDF',[
asciidoc,ascii2,
'Detta paket tillhandahåller binärfilerna. Observera att du inte kan bygga PDF-filer utan beroendena dblatex eller fop. Se metapaketen asciidoc-dblatex eller asciidoc-fop.']),
'asciidoc-common':('Grundläggande data- och konfigurationsfiler för asciidoc',[
asciidoc,ascii2,'Detta paket tillhandahåller grundläggande data- och konfigurationsfiler för paketet.']),
'indi-bin':('INDI-server, drivrutiner och verktyg',[
'INDI (Instrument-Neutral Device Interface) är ett distribuerat XML-baserat styrprotokoll för astronomiska instrument. INDI är litet, flexibelt, lätt att tolka, skalbart och tillståndslöst. Det stöder vanliga DCS-funktioner såsom fjärrstyrning, datainsamling och övervakning, med mera.',
'Detta paket innehåller INDI-servern, drivrutinerna för de astronomiska instrument som stöds och andra INDI-verktyg.']),
'libfaad3-0':('Freeware Advanced Audio Decoder – bibliotek med ABI 3',[
faac,features,'Detta paket innehåller det delade avkodningsbiblioteket med ABI 3.']),
'libfaar0':('Freeware Advanced Audio Resampler – bibliotek',[
faac,features,'Detta paket innehåller det delade omsamplingsbiblioteket.']),
'libwagon-provider-api-java':('Abstraktion för artefakttransport i Maven – leverantörs-API',[
'Wagon-projektet definierar ett enkelt API för att överföra resurser (artefakter) till och från arkiv. Ordet arkiv används här i den betydelse som är vanlig i Maven och avser en lagringsplats för artefakter. Det används också för att distribuera Mavens genererade webbplats till en server.',
'Wagon definierar ett enhetligt API och har för närvarande följande leverantörer:\n  * File\n  * HTTP\n  * HTTP lightweight\n  * FTP\n  * SSH/SCP\n  * WebDAV',
'Detta paket innehåller biblioteket wagon-provider-api.']),
'openmpi-common':('Bibliotek för högeffektiv meddelandeöverföring – gemensamma filer',[
'Open MPI är ett projekt som kombinerar tekniker och resurser från flera andra projekt (FT-MPI, LA-MPI, LAM/MPI och PACX-MPI) för att bygga det bästa möjliga MPI-biblioteket. Det är en helt ny implementation som följer MPI-3.1. Open MPI ger fördelar för system- och programvaruleverantörer, programutvecklare och datavetare.',
'Detta paket innehåller plattformsoberoende filer för Open MPI.'])
}
import re
names='''babel-belarusian|Babel-stöd för belarusiska
babel-bulgarian|Bidrag till Babel med stöd för bulgariska
babel-kazakh|Stöd för kazakiska i pdf/Xe/LuaLaTeX med babel och polyglossia
babel-russian|Rysk språkmodul för Babel
babel-serbian|Babel/Polyglossia-stöd för serbiska
babel-serbianc|Babel-modul för serbisk kyrillisk skrift
babel-ukrainian|Babel-stöd för ukrainska
bibstyles-ru|Ryska bibliografistilar
churchslavonic|Sätt dokument på kyrkslaviska med Unicode
cmcyr|Computer Modern-typsnitt med kyrilliska tillägg
cyrillic|Stöd för kyrilliska typsnitt i LaTeX
cyrillic-bin|Kyrillisk BibTeX och makeindex
cyrplain|Stöd för T2-kodning
disser|Klass och mallar för att sätta avhandlingar på ryska
eskd|Modern rysk textsättning
eskdx|Modern rysk textsättning
gost|BibTeX-stilar för formatering enligt GOST
hyphen-belarusian|Avstavningsmönster för belarusiska
hyphen-bulgarian|Avstavningsmönster för bulgariska
hyphen-churchslavonic|Avstavningsmönster för kyrkslaviska
hyphen-kazakh|Avstavningsmönster för kazakiska
hyphen-mongolian|Avstavningsmönster för mongoliska med kyrillisk skrift
hyphen-russian|Avstavningsmönster för ryska
hyphen-serbian|Avstavningsmönster för serbiska
hyphen-ukrainian|Avstavningsmönster för ukrainska
lcyw|Gör klassiska kyrilliska CM-typsnitt tillgängliga i LaTeX
lh|Kyrilliska typsnitt som stöder LaTeX:s standardkodningar
lhcyr|Ett icke-standardiserat schema för kyrillisk inmatning
lshort-bulgarian|Bulgarisk översättning av Short Introduction to LaTeX2e
lshort-mongol|Kort introduktion till LaTeX på mongoliska
lshort-russian|Rysk introduktion till LaTeX
lshort-ukr|Ukrainsk version av LaTeX-introduktionen
mnhyphn|Mongoliska avstavningsmönster i T2A-kodning
mongolian-babel|En språkdefinitionsfil för mongoliska i Babel
montex|Mongolsk LaTeX
mpman-ru|Rysk översättning av MetaPost-handboken
numnameru|Omvandlar ett tal till dess utskrivna namn på ryska
pst-eucl-translation-bg|Bulgarisk översättning av pst-eucl-dokumentationen
ruhyphen|Rysk avstavning
russ|LaTeX på ryska, utan babel
serbian-apostrophe|Kommandon för serbiska ord med apostrof
serbian-date-lat|Uppdaterad datumsättning för serbiska
serbian-def-cyr|Serbisk kyrillisk lokalisering
serbian-lig|Styr ligaturer i serbiska
t2|Stöd för T2-kodning
texlive-ru|TeX Live-handbok på ryska
texlive-sr|TeX Live-handbok på serbiska
ukrhyph|Avstavningsmönster för ukrainska
xecyrmongolian|Grundläggande stöd för sättning av kyrillisk mongoliska med (Xe|Lua)LaTeX'''
mapping=dict(line.split('|',1) for line in names.splitlines())
src=next(r for r in json.loads((root/'DDTP-ranked-draft-review-input-041.json').read_text()) if r['package']=='texlive-lang-cyrillic')
parts=re.split(r'\n[ \t]*\.[ \t]*\n',src['original_long'])
translated=['Stöd för kyrilliska skriftsystem (bulgariska, ryska, serbiska, ukrainska), även när latinska alfabet också kan användas.','Detta paket innehåller följande CTAN-paket:']
for part in parts[2:]:
 name=part.strip().split()[0]
 translated.append(name+' – '+mapping[name])
T['texlive-lang-cyrillic']=('TeX Live: kyrillisk skrift',translated)
short,parts=T['python3-rich-click']
a,b=parts[3].split('\n',1)
T['python3-rich-click']=(short,[*parts[:3],a,b])
for name in ('libfaad3-0','libfaar0'):
 short,parts=T[name]
 a,b=parts[1].split('\n .\n',1)
 T[name]=(short,[parts[0],a,b,parts[2]])

def formatted(parts):
 out=[]
 for p in parts:
  lines=[]
  for line in p.splitlines():
   m=re.match(r'( +)([*+-]) (.*)',line)
   if m:
    lines.append(textwrap.fill(m[3],78,initial_indent=m[1]+m[2]+' ',subsequent_indent=' '*(len(m[1])+2),break_on_hyphens=False))
   else:lines.append(textwrap.fill(line,75,initial_indent=' ',subsequent_indent=' ',break_on_hyphens=False))
  out.append('\n'.join(lines))
 return '\n .\n'.join(out)
rows=[]
for r in json.loads((root/'DDTP-ranked-draft-review-input-041.json').read_text()):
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
write_json(root/'DDTP-ranked-curated-041.json',rows)
print('Curated',len(rows))
