#!/usr/bin/env python3
"""Correct high-priority offline drafts against their signed English source."""
import json,re,textwrap
from ddtp_offline_review import connect,ROOT,sha,candidate_sha,structure_issues,triage
from ddtp_autonomous_intake import write_json
REVIEWS={
 'libduktape207':('Inbäddningsbar Javascript-motor, bibliotek',[
  'Duktape är en inbäddningsbar Javascript-motor med fokus på portabilitet och liten minnesförbrukning.',
  'Duktape är lätt att integrera i ett C/C++-projekt. Lägg till duktape.c, duktape.h och duk_config.h i bygget och använd Duktape API för att anropa Ecmascript-funktioner från C-kod och omvänt.',
  'Detta paket innehåller det delade biblioteket.'
 ],'Corrected memory footprint and function calls.'),
 'python3-gi':('Python 3-bindningar för gobject-introspection-bibliotek',[
  'GObject är ett abstraktionslager som möjliggör programmering med ett objektparadigm som är kompatibelt med många språk. Det är en del av Glib, kärnbiblioteket som används för att bygga GTK+ och GNOME.',
  'Detta paket innehåller generatorn för Python 3-bindningar till bibliotek som stöder gobject-introspection, det vill säga bibliotek som tillhandahåller ett gir1.2-<name>-<version>-paket. Med dessa paket kan biblioteken användas från Python 3.'
 ],'Restored gobject-introspection and the literal package pattern.'),
 'libgtk-4-1':('GTK-bibliotek för grafiska användargränssnitt',[
  'GTK är en plattformsoberoende verktygslåda för att skapa grafiska användargränssnitt. GTK erbjuder en komplett uppsättning widgetar och lämpar sig för projekt som sträcker sig från små engångsverktyg till fullständiga programpaket.',
  'Detta paket innehåller de delade biblioteken.'
 ],'Corrected Swedish compounds and agreement.'),
 'libavif16':('Bibliotek för hantering av .avif-filer',[
  'Målet med detta bibliotek är att tillhandahålla en lättanvänd, portabel C-implementation av AV1 Image File Format enligt beskrivningen på https://aomediacodec.github.io/av1-avif/.',
  'Detta paket tillhandahåller de delade biblioteksfilerna.'
 ],'Corrected the file extension and implementation wording.'),
 'libevent-2.1-7t64':('Bibliotek för asynkrona händelsemeddelanden',[
  'Libevent är ett bibliotek för asynkrona händelsemeddelanden som tillhandahåller en mekanism för att anropa en återanropsfunktion när en viss händelse inträffar på en fildeskriptor eller när en tidsgräns har nåtts.',
  'Det är avsett att ersätta den asynkrona händelseslingan i händelsedrivna nätverksservrar. För närvarande stöder libevent /dev/poll, kqueue(2), event ports, select(2), poll(2) och epoll(4).',
  'För bakåtkompatibilitet och för övergång till "libevent_core only" eller "libevent_core + libevent_extra" bygger källkodspaketet för libevent biblioteket libevent, som innehåller allt i libevent_core och libevent_extra.'
 ],'Corrected poll(2), callback and event loop terminology.'),
 'libc6-dev':('GNU C-biblioteket – utvecklingsbibliotek och headerfiler',[
  'Innehåller de symboliska länkar, headerfiler och objektfiler som behövs för att kompilera och länka program som använder C-standardbiblioteket.'
 ],'Translated symbolic links and header files correctly.')
}

def main():
 db=connect(); changed=[]
 with db:
  for name,(short,paras,note) in REVIEWS.items():
   row=db.execute("SELECT source,candidate,release,item FROM jobs WHERE package=? AND status IN ('model_pending','needs_check','qa_pending') ORDER BY rank LIMIT 1",(name,)).fetchone()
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
 write_json(ROOT/'DDTP-offline-priority-corrections-004.json',changed)
 print('Corrected',len(changed),'local drafts')
if __name__=='__main__':main()
