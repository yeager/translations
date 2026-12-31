#!/usr/bin/env python3
"""Correct high-priority offline drafts against their signed English source."""
import json,re,textwrap
from ddtp_offline_review import connect,ROOT,sha,candidate_sha,structure_issues,triage
from ddtp_autonomous_intake import write_json
REVIEWS={
 'libgnome-desktop-4-2t64':('Verktygsbibliotek för GNOME-skrivbordet – körfiler',[
  'Samlingen gnome-desktop tillhandahåller diverse verktygsfunktioner som används i flera komponenter av GNOME-skrivbordet men som saknar ett tillräckligt stabilt API för att ingå i centrala bibliotek som GLib och GTK.',
  'Detta bibliotek tillhandahåller diverse verktyg utan grafiskt gränssnitt (GUI), däribland isolerat skapande av bildminiatyrer, verktyg för lokalisering, övervakning av inaktivitetstid, ett förenklat gränssnitt till udev:s maskinvarudatabas, placering av processer i systemd-scope-enheter, tidsvisning för användare och information om tangentbordslayouter.'
 ],'Corrected localization, idle time, systemd scopes and keyboard terminology.'),
 'libasan8':('AddressSanitizer – snabb detektor för minnesfel',[
  'AddressSanitizer (ASan) är en snabb detektor för minnesfel. Den hittar fel där minne används efter att det har frigjorts samt buffertöverskridningar i heapen, på stacken och i globala data i C/C++-program.'
 ],'Preserved AddressSanitizer and clarified memory error terms.'),
 'libfreerdp-server3-3':('Fritt bibliotek för Remote Desktop Protocol (serverbibliotek)',[
  'FreeRDP är en fri klient- och serverimplementation av Remote Desktop Protocol (RDP).',
  'Detta paket innehåller det delade biblioteket med gemensamma serverfunktioner.'
 ],'Corrected libre versus gratis and preserved the protocol name.'),
 'libgnome-bg-4-2t64':('Verktygsbibliotek för bakgrundsbilder – körfiler',[
  'Samlingen gnome-desktop tillhandahåller diverse verktygsfunktioner som används i flera komponenter av GNOME-skrivbordet men som saknar ett tillräckligt stabilt API för att ingå i centrala bibliotek som GLib och GTK.',
  'Detta bibliotek tillhandahåller verktyg för att hantera bakgrundsbilder.'
 ],'Removed literal runtime wording and redundant English gloss.'),
 'libgupnp-1.6-0':('GObject-baserat bibliotek för UPnP',[
  'Ett GObject-baserat API för transparent hantering av UPnP.'
 ],'Preserved GObject and corrected the API description.'),
 'libecal-2.0-3':('Klientbibliotek för Evolutions kalendrar',[
  'Evolution är en integrerad svit för e-post, kalender, uppgifter och adressböcker från Novell, Inc.',
  'Detta paket är ett klientbibliotek för Evolutions kalender.'
 ],'Corrected product capitalization and calendar terminology.')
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
 write_json(ROOT/'DDTP-offline-priority-corrections-008.json',changed)
 print('Corrected',len(changed),'local drafts')
if __name__=='__main__':main()
