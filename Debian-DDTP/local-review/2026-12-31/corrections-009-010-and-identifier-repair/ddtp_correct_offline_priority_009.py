#!/usr/bin/env python3
"""Correct high-priority offline drafts against their signed English source."""
import json,re,textwrap
from ddtp_offline_review import connect,ROOT,sha,candidate_sha,structure_issues,triage
from ddtp_autonomous_intake import write_json
REVIEWS={
 'libedata-cal-2.0-2t64':('Bakgrundsbibliotek för Evolutions kalendrar',[
  'Evolution är en integrerad svit för e-post, kalender, uppgifter och adressböcker från Novell, Inc.',
  'Detta paket är ett bakgrundsbibliotek för Evolutions kalendrar.'
 ],'Corrected backend versus interface and product capitalization.'),
 'libedataserverui-1.2-4t64':('Verktygsbibliotek för Evolutions dataservrar',[
  'Dataservern, kallad ”Evolution Data Server”, ansvarar för att hantera kalender- och adressboksinformation.',
  'Detta paket är ett verktygsbibliotek för användargränssnittet till evolution-data-server (UI).'
 ],'Clarified UI utility scope and preserved the project name.'),
 'libgail-3-0t64':('GNOME:s bibliotek för tillgänglighet – delade bibliotek',[
  'Gail implementerar ATK-gränssnitt för GTK-widgetar som kan läsas in dynamiskt vid körning av ett GTK-program. När de har lästs in får de delar av ett program som använder vanliga GTK-widgetar grundläggande tillgänglighetsstöd, utan att programmet behöver ändras.',
  'Detta paket innehåller det delade biblioteket.'
 ],'Corrected GTK accessibility wording and compound spacing.'),
 'libgupnp-dlna-2.0-4':('DLNA-verktygsbibliotek för GUPnP',[
  'Ett litet verktygsbibliotek som är avsett att underlätta DLNA-relaterade uppgifter, till exempel att gissa medieprofiler och transkoda till en angiven profil.'
 ],'Corrected profile guessing and Swedish compounds.'),
 'libxapian30':('Sökmotorbibliotek',[
  'Detta paket innehåller Xapians centrala bibliotek för körning.',
  'Xapians sökmotorbibliotek är en mycket anpassningsbar verktygslåda som gör det enkelt för utvecklare att lägga till avancerad indexering och sökning i sina egna program. Det implementerar den probabilistiska modellen för informationssökning och tillhandahåller rangordnad fritextsökning, relevansåterkoppling, frassökning, boolesk sökning, ordstamsreducering samt samtidig uppdatering och sökning. Det är mycket skalbart och kan arbeta med samlingar som innehåller hundratals miljoner dokument.'
 ],'Corrected phrase searching and stemming terminology.'),
 'libgcc-14-dev':('GCC:s stödbibliotek (utvecklingsfiler)',[
  'Detta paket innehåller de headerfiler och statiska biblioteksfiler som behövs för att bygga C-program som använder libgcc, libgomp, libquadmath, libssp eller libitm.'
 ],'Corrected header-file terminology and preserved library names.')
}

def main():
 db=connect(); changed=[]
 with db:
  for name,(short,paras,note) in REVIEWS.items():
   row=db.execute("SELECT source,candidate,release,item FROM jobs WHERE package=? AND status IN ('model_pending','needs_check','qa_pending','local_compared') ORDER BY rank LIMIT 1",(name,)).fetchone()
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
 write_json(ROOT/'DDTP-offline-priority-corrections-009.json',changed)
 print('Corrected',len(changed),'local drafts')
if __name__=='__main__':main()
