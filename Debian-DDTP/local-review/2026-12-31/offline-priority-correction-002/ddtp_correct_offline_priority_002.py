#!/usr/bin/env python3
"""Correct specific source-compared offline drafts, retaining superseded records."""
import json,re,textwrap,time
from ddtp_offline_review import connect,ROOT,sha,candidate_sha,structure_issues,triage
from ddtp_autonomous_intake import write_json
REVIEWS={
 'libboost-filesystem-dev':('Filsystemsåtgärder i C++ (standardversion)',[
  'Detta paket ingår i samlingen Boost C++ Libraries.',
  'Boost Filesystem Library erbjuder portabla funktioner för att undersöka och ändra sökvägar, filer och kataloger. Syftet är att underlätta portabla skriptliknande åtgärder i C++-program.',
  'Detta är ett beroendepaket som beror på Debians standardversion av Boost (för närvarande 1.92).'
 ],'Replaced literal facilities wording and preserved the Boost version.'),
 'libavdevice-dev':('FFmpeg-bibliotek för in- och utdataenheter (utvecklingsfiler)',[
  'FFmpeg är ett ledande ramverk för multimedia som kan avkoda, koda, transkoda, multiplexera, demultiplexera, strömma, filtrera och spela upp nästan allt som människor och maskiner har skapat. Det stöder såväl mycket gamla och ovanliga format som de allra senaste.',
  'Biblioteket tillhandahåller ett generellt ramverk för att hämta data från och återge data till vanliga in- och utdataenheter för multimedia. Det stöder flera sådana enheter, däribland Video4Linux2, VfW, DShow och ALSA.',
  'Detta paket innehåller utvecklingsfilerna för biblioteket.'
 ],'Corrected multimedia terminology and preserved device names.'),
 'lib32quadmath0':('GCC:s matematikbibliotek med fyrdubbel precision (32 bitar)',[
  'Ett bibliotek som tillhandahåller matematiska funktioner med fyrdubbel precision på plattformar som stöder datatypen __float128. Biblioteket används för att tillhandahålla typen REAL(16) i GNU Fortran-kompilatorn på sådana plattformar.'
 ],'Clarified target platforms and retained numeric type identifiers.'),
 'libnorm-dev':('NACK-Oriented Reliable Multicast (NORM) – utvecklingsfiler',[
  'NORM-protokollet är utformat för att ge tillförlitlig transport från ände till ände av stora dataobjekt eller dataströmmar via allmänna tjänster för IP-gruppsändningsroutning och vidarebefordran. libnorm tillhandahåller ett delat bibliotek och ett API för protokollet.',
  'Detta paket innehåller utvecklingsfilerna för norm.'
 ],'Clarified end-to-end transport and the shared library.'),
 'python3-oslo.i18n':('Verktyg för internationalisering i Oslo – Python 3.x',[
  'Biblioteket oslo.i18n innehåller verktyg för internationalisering (i18n), särskilt för översättning av textsträngar i ett program eller bibliotek.',
  'Detta paket innehåller modulen för Python 3.x.'
 ],'Corrected internationalization terminology and Python version wording.'),
 'libsubunit-dev':('Enhetstestningsprotokoll – utvecklingsfiler och statiskt bibliotek',[
  'subunit är ett protokoll för rapportering av testaktivitet. Det gör det möjligt att köra tester på distans eller spara resultat från testkörningar för senare granskning.',
  'Paketet libsubunit-dev innehåller C-headerfilerna för utveckling, datafilen för pkgconfig och en statisk version av biblioteket.'
 ],'Preserved the subunit name, remote tests and development files.')
}

def main():
 db=connect(); changed=[]
 with db:
  for name,(short,paras,note) in REVIEWS.items():
   row=db.execute("SELECT source,candidate,release,item FROM jobs WHERE package=? AND status IN ('model_pending','needs_check') ORDER BY rank LIMIT 1",(name,)).fetchone()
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
 write_json(ROOT/'DDTP-offline-priority-corrections-002.json',changed)
 print('Corrected',len(changed),'local drafts')
if __name__=='__main__':main()
