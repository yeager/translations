#!/usr/bin/env python3
"""Correct high-priority offline drafts against their signed English source."""
import json,re,textwrap
from ddtp_offline_review import connect,ROOT,sha,candidate_sha,structure_issues,triage
from ddtp_autonomous_intake import write_json
REVIEWS={
 'cpp-14':('GNU C-förprocessor',[
  'En makroprocessor som GNU C-kompilatorn använder automatiskt för att omvandla program före själva kompileringen.',
  'Detta paket har skilts från gcc för dem som behöver förprocessorn men inte kompilatorn.'
 ],'Corrected the preprocessor terminology.'),
 'libcanberra-gtk3-0':('GTK+ 3.0-hjälpbibliotek för uppspelning av widgetljud med libcanberra',[
  'libcanberra-gtk tillhandahåller några funktioner som förenklar användningen av libcanberra från GTK+ 3.0.',
  'Sammanhangsinformation behövs för att spela upp händelseljud. Detta bibliotek kan hjälpa till att direkt sammanställa egenskapslistor för händelseljud utifrån aktiva GtkWidget-objekt eller GdkEvent-händelser.'
 ],'Corrected event sound property lists and widget terminology.'),
 'libbrlapi0.8':('Åtkomst till punktskriftsdisplayer via BRLTTY – delat bibliotek',[
  'BRLTTY är en bakgrundsprocess som ger en blind person tillgång till konsolen (textläge) med hjälp av en punktskriftsdisplay. Den styr punktskriftsdisplayen och ger fullständig möjlighet att granska skärmen.',
  'BrlAPI är ett bibliotek som ger ett program åtkomst till en punktskriftsdisplay och låter det skriva punktskrift.',
  'Detta paket innehåller det delade bibliotek som behövs för att köra program som behöver kommunicera med en punktskriftsdisplay.'
 ],'Corrected display access and screen review wording.'),
 'libhandy-1-0':('Bibliotek med GTK-widgetar för mobiltelefoner',[
  'libhandy tillhandahåller GTK-widgetar och GObjects för att underlätta utveckling av program för mobiltelefoner.',
  'Detta paket innehåller det delade biblioteket.'
 ],'Corrected Swedish compounds and retained GObjects.'),
 'gir1.2-gtk-3.0':('GTK-bibliotek för grafiska användargränssnitt – gir-bindningar',[
  'GTK är en plattformsoberoende verktygslåda för att skapa grafiska användargränssnitt. GTK erbjuder en komplett uppsättning widgetar och lämpar sig för projekt som sträcker sig från små engångsverktyg till fullständiga programpaket.',
  'Andra paket som använder GIRepository-formatet kan använda detta paket för att generera dynamiska bindningar.'
 ],'Corrected GTK terminology and clarified the purpose of the bindings.'),
 'libraw1394-11':('Bibliotek för direkt åtkomst till IEEE 1394-bussen (FireWire)',[
  'libraw1394 är det enda gränssnitt som stöds för kärnsidan raw1394 i Linux IEEE-1394-delsystemet, vilket ger användarrymden direkt åtkomst till de anslutna 1394-bussarna. Via libraw1394/raw1394 kan program skicka data direkt till och ta emot data från andra noder utan att behöva en kärndrivrutin för det aktuella protokollet.'
 ],'Corrected kernel-side raw1394 and bus terminology.')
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
 write_json(ROOT/'DDTP-offline-priority-corrections-005.json',changed)
 print('Corrected',len(changed),'local drafts')
if __name__=='__main__':main()
