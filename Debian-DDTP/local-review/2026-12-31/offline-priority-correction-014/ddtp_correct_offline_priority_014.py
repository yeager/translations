#!/usr/bin/env python3
"""Correct offline drafts after comparing signed English descriptions."""
import json,re,textwrap
from ddtp_offline_review import connect,ROOT,sha,candidate_sha,structure_issues,triage
from ddtp_autonomous_intake import write_json
REVIEWS={
 'libjack-jackd2-0':('JACK Audio Connection Kit (delade bibliotek)',[
  'JACK är en ljudserver med låg latens som låter flera program ansluta till en ljudenhet och dela ljud sinsemellan.',
  'Detta paket innehåller de delade biblioteken.'
 ],'Clarified audio sharing between applications.'),
 'libvlccore9':('Basbibliotek för VLC och dess moduler',[
  'VLC är VideoLAN-projektets mediespelare. Den spelar upp MPEG, MPEG-2, MPEG-4, DivX, MOV, WMV, QuickTime, WebM, FLAC, MP3, Ogg/Vorbis-filer, DVD-skivor, VCD-skivor, poddar och multimedieströmmar från olika nätverkskällor.',
  'Detta paket innehåller det delade bibliotek som VLC-moduler och libvlc behöver.'
 ],'Corrected pronoun agreement and preserved supported formats.'),
 'libkf5authcore5':('Abstraktion för systempolicy och autentiseringsfunktioner',[
  'KAuth är ett ramverk som låter program utföra åtgärder som en privilegierad användare.',
  'KAuth ingår i KDE Frameworks 5.'
 ],'Preserved the KDE Frameworks product name.'),
 'libmagickcore-7.q16-10':('Bibliotek på låg nivå för bildmanipulering – kvantdjup Q16',[
  'MagickCore API är ett gränssnitt på låg nivå mellan C-programmeringsspråket och ImageMagicks bildhanteringsbibliotek. Det rekommenderas endast för mycket erfarna programmerare. Till skillnad från MagickWand C API, som bara använder ett fåtal ogenomskinliga typer och åtkomstfunktioner, ger MagickCore nästan uteslutande direkt åtkomst till strukturmedlemmarna.',
  'Detta paket innehåller de C-bibliotek som behövs för att köra körbara filer som använder MagickCore.',
  'Denna version av libmagickcore är kompilerad för ett kanaldjup på 16 bitar (Q16).'
 ],'Corrected mistranslation of wizard-level and preserved API distinctions.'),
 'g++-14':('GNU C++-kompilator',[
  'Detta är GNU C++-kompilatorn, en förhållandevis portabel optimerande kompilator för C++.'
 ],'Corrected compiler compound and agreement.'),
 'g++-14-x86-64-linux-gnu':('GNU C++-kompilator för arkitekturen x86_64-linux-gnu',[
  'Detta är GNU C++-kompilatorn, en förhållandevis portabel optimerande kompilator för C++.',
  'Detta paket innehåller en C++-korskompilator för arkitekturen x86_64-linux-gnu.'
 ],'Corrected cross-compiler wording and preserved target architecture.'),
 'libgtksourceview-4-0':('Delade bibliotek för GTK+-komponenten för syntaxfärgläggning',[
  'GtkSourceView är en textkomponent som utökar standardkomponenten GtkTextView i GTK+ 3.x. Den förbättrar GtkTextView genom att erbjuda syntaxfärgläggning och andra funktioner som är typiska för en källkodsredigerare.',
  'Detta paket innehåller de delade bibliotek som program behöver för att använda komponenten.'
 ],'Translated syntax highlighting and clarified the widget relationship.'),
 'libopencv-core410':('Kärnbibliotek för datorseende',[
  'Detta paket innehåller OpenCV:s (Open Computer Vision) kärnbibliotek för körning.',
  'Open Computer Vision Library är en samling algoritmer och exempelkod för olika datorseendeproblem. Biblioteket är kompatibelt med IPL (Intel’s Image Processing Library) och kan använda IPP (Intel’s Integrated Performance Primitives), om det finns tillgängligt, för bättre prestanda.',
  'OpenCV tillhandahåller portabla datatyper och operatorer på låg nivå samt funktioner på hög nivå för videoinhämtning, bildbehandling och analys, strukturanalys, rörelseanalys och objektspårning, objektigenkänning, kamerakalibrering och 3D-rekonstruktion.'
 ],'Translated remaining English technical prose and preserved library names.'),
 'libopencv-imgproc410':('Bibliotek för bildbehandling inom datorseende',[
  'Detta paket innehåller OpenCV:s (Open Computer Vision) körbibliotek för bildbehandling.',
  'Open Computer Vision Library är en samling algoritmer och exempelkod för olika datorseendeproblem. Biblioteket är kompatibelt med IPL (Intel’s Image Processing Library) och kan använda IPP (Intel’s Integrated Performance Primitives), om det finns tillgängligt, för bättre prestanda.',
  'OpenCV tillhandahåller portabla datatyper och operatorer på låg nivå samt funktioner på hög nivå för videoinhämtning, bildbehandling och analys, strukturanalys, rörelseanalys och objektspårning, objektigenkänning, kamerakalibrering och 3D-rekonstruktion.'
 ],'Translated remaining English technical prose and preserved library names.')
}

def main():
 db=connect(); changed=[]
 with db:
  for name,(short,paras,note) in REVIEWS.items():
   row=db.execute("SELECT source,candidate,release,item FROM jobs WHERE package=? AND status IN ('model_pending','needs_check','qa_pending','local_compared','assistant_compared') ORDER BY rank LIMIT 1",(name,)).fetchone()
   if not row:continue
   source,old,release,raw=row;r=json.loads(raw)
   assert sha(r['original_short'],r['original_long'])==source
   assert len(re.split(r'\n[ \t]*\.[ \t]*\n',r['original_long'].strip()))==len(paras)
   long='\n .\n'.join(textwrap.fill(p,79,initial_indent=' ',subsequent_indent=' ',
       break_long_words=False,break_on_hyphens=False) for p in paras)
   r.update(candidate_short=short,candidate_long=long,local_source_comparison_note=note,
            advisory_only=True,language_checked=False,second_pass_checked=False)
   new=candidate_sha(r)
   if new==old or structure_issues(r['original_long'],long):raise ValueError(name)
   flags=triage(r)['issues']
   if flags:raise ValueError((name,flags))
   db.execute("UPDATE jobs SET status='superseded' WHERE package=? AND source=? AND candidate=?",(name,source,old))
   db.execute('INSERT OR IGNORE INTO jobs(package,source,candidate,rank,release,item,status) VALUES(?,?,?,?,?,?,?)',
      (name,source,new,r['popcon_rank'],release,json.dumps(r,ensure_ascii=False),'qa_pending'))
   changed.append(dict(package=name,source_sha256=source,previous_candidate_sha256=old,
                       candidate_sha256=new,note=note))
 write_json(ROOT/'DDTP-offline-priority-corrections-014.json',changed)
 print('Corrected',len(changed),'local drafts')
if __name__=='__main__':main()
