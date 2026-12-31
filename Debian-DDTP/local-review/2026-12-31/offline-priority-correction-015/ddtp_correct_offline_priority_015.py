#!/usr/bin/env python3
"""Correct offline drafts after comparing signed English descriptions."""
import json,re,textwrap
from ddtp_offline_review import connect,ROOT,sha,candidate_sha,structure_issues,triage
from ddtp_autonomous_intake import write_json
REVIEWS={
 'libglibmm-2.68-1t64':('C++-omslag för GLib-verktygslådan (delade bibliotek)',[
  'GLib är ett generellt lågnivåbibliotek som främst används av GTK+/GNOME-program men som också är användbart för andra program. glibmm är C++-omslaget för GLib.',
  'Detta paket innehåller delade bibliotek.'
 ],'Corrected the wrapper terminology.'),
 'libpangomm-2.48-1t64':('C++-omslag för pango (delade bibliotek)',[
  'Pangomm är ett C++-omslag för pangobiblioteket. Det var ursprungligen en del av gtkmm och tillhandahåller praktiska C++-gränssnitt för att hantera både layout och internationalisering av text i grafiska program.',
  'Paketet innehåller det delade biblioteket.'
 ],'Clarified the history and preserved the library names.'),
 'libcfitsio10t64':('Delat bibliotek för in- och utmatning av FITS-filer',[
  'FITS (Flexible Image Transport System) är ett dataformat som främst används inom astronomin. cfitsio är ett bibliotek med ANSI C-rutiner för att läsa och skriva datafiler i FITS-format. Det innehåller också en uppsättning omslagsrutiner som kan anropas från Fortran.',
  'Detta paket innehåller det som behövs för att köra program som använder biblioteket.'
 ],'Corrected Fortran-callable wrapper and FITS terminology.'),
 'libkf6filemetadata-bin':('Bibliotek för att extrahera filmetadata',[
  'Detta bibliotek används för att extrahera filmetadata.',
  'kfilemetadata ingår i KDE Frameworks.',
  'Detta paket innehåller insticksmodulerna för filtyper.'
 ],'Preserved KDE Frameworks and clarified the file-type plugins.'),
 'libkpim6gapicore6':('Kärnbibliotek för integrering med Googles tjänste-API:er',[
  'Detta paket ingår i libkgapi.'
 ],'Corrected the API compound and preserved the library name.'),
 'libgtksourceview-4-common':('Gemensamma filer för GTK+-komponenten för syntaxfärgläggning',[
  'GtkSourceView är en textkomponent som utökar standardkomponenten GtkTextView i GTK+ 3.x. Den förbättrar GtkTextView genom att erbjuda syntaxfärgläggning och andra funktioner som är typiska för en källkodsredigerare.',
  'Detta paket innehåller språkspecifikationsfilerna för Ada, C, C++, C#, CSS, ".desktop", ".diff" (programfixar), Fortran 95, GtkRC, Haskell, HTML, IDL, ".ini", Java, JavaScript, LaTeX, Lua, MSIL, Nemerle, Pascal, Perl, PHP, ".po" (gettext), Python, R, Ruby, sh, SQL, Tcl, Texinfo, VB.NET, Verilog, VHDL och XML.'
 ],'Translated syntax highlighting and retained the complete language list.'),
 'default-jre-headless':('Standardmiljö för Java eller Javakompatibel körning (utan grafiskt gränssnitt)',[
  'Detta beroendepaket pekar på den körmiljö för Java eller Java-kompatibel körmiljö som rekommenderas för denna arkitektur, vilket är openjdk-25-jre-headless för loong64.',
  'Paketet används som beroende för paket som inte behöver någon grafisk skärm vid körning.'
 ],'Corrected runtime terminology and preserved the architecture and package name.'),
 'libnvpair3linux':('Solaris-bibliotek för namn-värde-par för Linux',[
  'Detta bibliotek tillhandahåller rutiner för att packa och packa upp namn-värde-par (nv-par) för överföring av data över processgränser, mellan kärnan och användarutrymmet och för eventuell lagring i filer på disk.'
 ],'Clarified the data transport and storage operations.')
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
 write_json(ROOT/'DDTP-offline-priority-corrections-015.json',changed)
 print('Corrected',len(changed),'local drafts')
if __name__=='__main__':main()
