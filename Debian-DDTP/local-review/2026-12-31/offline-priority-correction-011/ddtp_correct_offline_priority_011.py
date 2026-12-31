#!/usr/bin/env python3
"""Correct high-priority offline drafts against their signed English source."""
import json,re,textwrap
from ddtp_offline_review import connect,ROOT,sha,candidate_sha,structure_issues,triage
from ddtp_autonomous_intake import write_json
REVIEWS={
 'libkf6dbusaddons-data':('Klassbibliotek för QtDBus',[
  'KDBusAddons tillhandahåller praktiska klasser ovanpå QtDBus samt ett API för att skapa KDED-moduler.',
  'Detta paket innehåller översättningarna.'
 ],'Corrected QtDBus capitalization and KDED terminology.'),
 'kded6':('Utökningsbar bakgrundsprocess för sessionstjänster',[
  'KDED körs i bakgrunden och utför ett antal små uppgifter. Vissa av dem är inbyggda, andra startas vid behov.'
 ],'Corrected extensible and on-demand wording.'),
 'kio6':('Abstraktion för åtkomst till resurser och nätverk',[
  'KDE:s ramverk för in- och utmatning tillhandahåller ett gemensamt API för att arbeta med filer, oavsett om de finns lokalt eller på en fjärrserver. KIO-slaveprocesser ger dessutom stöd för enskilda protokoll. Några särskilt användbara är http, ftp, sftp, smb, nfs, ssh (fish), man, tar och zip.'
 ],'Corrected resource access wording and restored literal protocol names.'),
 'libqpdf30':('Körbibliotek för PDF-omvandling och granskning',[
  'QPDF är ett program som från kommandoraden kan linearisera (webboptimera), kryptera (lösenordsskydda), dekryptera och granska PDF-filer. Det utför dessa och andra strukturella omvandlingar som bevarar innehållet genom att läsa en PDF-fil och skapa en ny. Det erbjuder också många funktioner för utvecklare av program som skapar PDF-filer och för dem som vill undersöka en PDF-fils inre för att lära sig mer om hur den fungerar.',
  'QPDF kan läsa PDF-filer som använder komprimerade objektströmmar, vilka stöds av nyare PDF-program, och omvandla dem till filer som kan läsas av äldre visare. Det kan också kontrollera PDF-filer efter strukturfel, undersöka strömmars innehåll eller extrahera objekt. QPDF är inte ett program för att skapa eller visa PDF-innehåll. Det kan varken skapa PDF-filer från grunden eller visa dem.',
  'Detta paket innehåller qpdf-biblioteken för körning som behövs för att köra program som länkar till qpdf-biblioteket.'
 ],'Clarified content-preserving transformations and PDF capabilities.'),
 'libkf6codecs-data':('Samling metoder för strängbearbetning',[
  'KCodecs tillhandahåller en samling metoder för att bearbeta strängar med olika kodningar.',
  'Detta paket innehåller översättningarna.'
 ],'Corrected collection and KCodecs naming.'),
 'libwnck-3-0':('Window Navigator Construction Kit – körfiler',[
  'Ett bibliotek för att skriva arbetsytaväxlare och aktivitetslistor.',
  'Detta paket innehåller filer som behövs vid körning.'
 ],'Corrected runtime terminology while preserving the project name.')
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
 write_json(ROOT/'DDTP-offline-priority-corrections-011.json',changed)
 print('Corrected',len(changed),'local drafts')
if __name__=='__main__':main()
