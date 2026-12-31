#!/usr/bin/env python3
"""Compare the highest-ranked eligible unfinished signed descriptions."""
import csv,hashlib,json,textwrap
from ddtp_build_debian_fallback import ROOT,INDEX,descriptions,verify_indexes
from ddtp_queue_correct_worker import sha,candidate_sha
from ddtp_structure_gate import structure_issues
T={
'libtinfo6':('Delat lågnivåbibliotek för terminfo och terminalhantering',['Ncurses-bibliotekets rutiner är en terminaloberoende metod för att uppdatera teckenskärmar med rimlig optimering.','Det här paketet innehåller det delade lågnivåbiblioteket för terminfo.']),
'libjson-c5':('Bibliotek för hantering av JSON – delat bibliotek',['Det här biblioteket gör det enkelt att skapa JSON-objekt i C, skriva ut dem som JSON-formaterade strängar och tolka JSON-formaterade strängar tillbaka till JSON-objektens representation i C.']),
'libffi8':('Bibliotek för främmande funktionsgränssnitt – körningsbibliotek',['Ett främmande funktionsgränssnitt är den vanliga benämningen på det gränssnitt som låter kod skriven i ett språk anropa kod skriven i ett annat språk.']),
'libatomic1':('Stödbibliotek med inbyggda __atomic-funktioner',['Biblioteket tillhandahåller inbyggda __atomic-funktioner. När ett atomärt anrop inte kan omvandlas till låsfria instruktioner gör GCC anrop till det här biblioteket.']),
'libjpeg62-turbo':('JPEG-körningsbiblioteket libjpeg-turbo',['JPEG-biblioteket libjpeg-turbo är ett bibliotek för hantering av JPEG-filer.','libjpeg-turbo är en JPEG-kodek som använder SIMD-instruktioner (MMX, SSE2, NEON) för att påskynda grundläggande JPEG-komprimering och dekomprimering på x86-, x86-64- och ARM-system. JPEG-biblioteket libjpeg-turbo är API- och ABI-kompatibelt med IJG:s JPEG-bibliotek.','Det här paketet innehåller det delade körningsbiblioteket.']),
'libdrm2':('Användarrymdsgränssnitt till kärnans DRM-tjänster – körningsbibliotek',['Det här biblioteket implementerar användarrymdsgränssnittet till kärnans DRM-tjänster. DRM står för ”Direct Rendering Manager”, som är kärnans del av ”Direct Rendering Infrastructure” (DRI). DRI används för närvarande i Linux för att tillhandahålla maskinvaruaccelererade OpenGL-drivrutiner.','Det här paketet tillhandahåller körningsmiljön för libdrm.']),
'libgomp1':('Stödbibliotek för GCC:s OpenMP (GOMP)',['GOMP är en implementation av OpenMP för kompilatorerna för C, C++ och Fortran i GNU Compiler Collection.']),
'libgdbm6t64':('Databasrutiner för GNU dbm – körningsversion',['GNU dbm (”gdbm”) är ett bibliotek med databasfunktioner som använder utökningsbar hashning och fungerar ungefär som de vanliga UNIX-funktionerna i ”dbm”.','Grundläggande användning av ”gdbm” är att lagra nyckel/värde-par i en datafil och därmed ge en beständig version av den abstrakta datatypen ”dictionary” (”hash” för Perl-programmerare).']),
'libduktape207':('Inbäddningsbar JavaScript-motor – bibliotek',['Duktape är en inbäddningsbar JavaScript-motor med fokus på portabilitet och litet resursavtryck.','Duktape är enkelt att integrera i ett C/C++-projekt. Lägg till duktape.c, duktape.h och duk_config.h i bygget och använd Duktape-API:t för att anropa ECMAScript-funktioner från C-kod och omvänt.','Det här paketet innehåller det delade biblioteket.']),
'python3-gi':('Python 3-bindningar för gobject-introspection-bibliotek',['GObject är ett abstraktionslager som möjliggör programmering enligt en objektmodell i många olika språk. Det ingår i GLib, kärnbiblioteket som används för att bygga GTK+ och GNOME.','Det här paketet innehåller en generator för Python 3-bindningar till bibliotek som stöder gobject-introspection, det vill säga som tillhandahåller ett gir1.2-<name>-<version>-paket. Med dessa paket kan biblioteken användas från Python 3.']),
'liblerc4':('Bibliotek för rasterkomprimering med begränsat fel',['LERC är ett bild- eller rasterformat med öppen källkod som stöder snabb kodning och avkodning för alla pixeltyper, inte bara RGB eller Byte. Användaren anger det största komprimeringsfelet per pixel vid kodningen, så att ursprungsbildens precision bevaras inom de angivna felgränserna.']),
'libexif12':('Bibliotek för tolkning av EXIF-filer',['De flesta digitalkameror skapar EXIF-filer, som är JPEG-filer med extra taggar som innehåller information om bilden. EXIF-biblioteket gör det möjligt att tolka en EXIF-fil och läsa data från dessa taggar.']),
}
def main():
 verify_indexes()
 with (ROOT/'.ddtp-current-popcon.tsv').open() as f:
  rank={r['paket']:r for r in csv.DictReader(f,delimiter='\t')}
 out=[]
 for file in ('Translation-en.xz','Translation-contrib-en.xz'):
  for md,n,lines in descriptions(INDEX/file):
   if n not in T or not lines[0].startswith('Description-en: '):continue
   short=lines[0].split(': ',1)[1];long='\n'.join(lines[1:])
   if md!=rank[n]['beskrivnings_md5'] or hashlib.md5((short+'\n'+long+'\n').encode()).hexdigest()!=md:continue
   sv,parts=T[n]
   translated='\n .\n'.join(textwrap.fill(p,76,initial_indent=' ',subsequent_indent=' ',break_long_words=False,break_on_hyphens=False) for p in parts)
   if structure_issues(long,translated):raise ValueError(n)
   row=dict(package=n,description_md5=md,popcon_rank=int(rank[n]['popcon_rank']),
     original_short=short,original_long=long,candidate_short=sv,candidate_long=translated,
     source_sha256=sha(short,long),language_checked=True,second_pass_checked=True,
     review_note='Compared source meaning, identifiers and paragraph structure.',
     review_stage='local_assistant_source_comparison')
   row['candidate_sha256']=candidate_sha(row);out.append(row)
 assert len(out)==len(T)
 out.sort(key=lambda r:r['popcon_rank'])
 (ROOT/'DDTP-ubuntu-proposals-047.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
 print('Compared',len(out))
if __name__=='__main__':main()
