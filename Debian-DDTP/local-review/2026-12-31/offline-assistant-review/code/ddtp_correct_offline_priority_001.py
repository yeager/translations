#!/usr/bin/env python3
"""Correct specific source-compared offline drafts, retaining superseded records."""
import json,re,textwrap,time
from ddtp_offline_review import connect,ROOT,sha,candidate_sha,structure_issues,triage
from ddtp_autonomous_intake import write_json
REVIEWS={
 'kde-config-screenlocker':('KCM-modul för kscreenlocker',[
  'KDE:s systeminställningsmodul för att konfigurera kscreenlocker.',
  'kscreenlocker kan konfigureras för att stödja PAM-systemet ("Pluggable Authentication Modules") för lösenordskontroll när skärmen låses upp.',
  'PAM är ett flexibelt, konfigurerbart system för användarautentisering som fungerar transparent för program på FreeBSD, Solaris och Linux (och kanske andra Unix-system).',
  'Information om PAM finns på dess webbplats http://www.kernel.org/pub/linux/libs/pam/ (trots placeringen är informationen INTE Linux-specifik).',
  'Paketet innehåller KCM-inställningsmodulen för kscreenlocker.'
 ],'Corrected the KCM name, PAM expansion and authentication description.'),
 'libxalan2-java':('XSLT-processor i Java (XSL Transformations)',[
  'Xalan-Java är en XSLT-processor som omvandlar XML-dokument till HTML, text eller andra typer av XML-dokument. Den implementerar W3C:s rekommendationer för XSL Transformations (XSLT) och XML Path Language (XPath). Den kan användas från kommandoraden, i en applet eller en servlet, eller som en modul i andra program.'
 ],'Corrected compound words and preserved XSLT, XPath and execution contexts.'),
 'firefox-esr-l10n-ga-ie':('Språkpaket för Firefox ESR på iriska (Irland)',[
  'Firefox ESR är en kraftfull, utbyggbar webbläsare med stöd för modern teknik för webbapplikationer.',
  'Detta paket innehåller lokaliseringen av Firefox ESR till iriska (Irland).'
 ],'Corrected language name and Swedish agreement.'),
 'libkeduvocdocument-data':('Översättningar för KEduVocDocument',[
  'Detta paket innehåller utvecklingsfiler för att bygga programvara som använder biblioteket KEduVocDocument.',
  'Detta paket innehåller arkitekturoberoende datafiler för KEduVocDocument.',
  'Paketet är en del av KDE:s utbildningsmodul.'
 ],'Preserved development and architecture-independent file claims.'),
 'python3-django-mailman3':('Django-bibliotek för samverkan med Mailman3 (Python 3)',[
  'Detta paket innehåller bibliotek och mallar för Django-baserade gränssnitt som samverkar med Mailman.',
  'Detta paket innehåller Python 3-versionen av biblioteket.'
 ],'Corrected Swedish compounds and interaction wording.'),
 'r-cran-bbmisc':('Diverse hjälpfunktioner för B. Bischl',[
  'Diverse hjälpfunktioner för och från B. Bischl och några andra, främst för paketutveckling.'
 ],'Removed informal wording while preserving attribution.')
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
 write_json(ROOT/'DDTP-offline-priority-corrections-001.json',changed)
 print('Corrected',len(changed),'local drafts')
if __name__=='__main__':main()
