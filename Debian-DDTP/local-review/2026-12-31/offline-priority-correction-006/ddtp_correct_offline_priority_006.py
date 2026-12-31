#!/usr/bin/env python3
"""Correct high-priority offline drafts against their signed English source."""
import json,re,textwrap
from ddtp_offline_review import connect,ROOT,sha,candidate_sha,structure_issues,triage
from ddtp_autonomous_intake import write_json
REVIEWS={
 'dconf-cli':('Enkelt lagringssystem för konfiguration – verktyg',[
  'DConf är en databas på låg nivå för nycklar och värden, avsedd att lagra inställningar för skrivbordsmiljöer.',
  'Detta paket innehåller kommandoradsverktygen. Observera att DConf inte är kopplat till det äldre Debianpaketet med namnet dconf.'
 ],'Clarified key/value storage and the unrelated older package.'),
 'libedata-book-1.2-27t64':('Bakgrundsbibliotek för adressböcker i Evolution',[
  'Evolution är en integrerad svit för e-post, kalender, uppgifter och adressböcker från Novell, Inc.',
  'Detta paket är ett bakgrundsbibliotek för Evolutions adressböcker.'
 ],'Corrected backend terminology and product capitalization.'),
 'libebackend-1.2-11t64':('Verktygsbibliotek för Evolutions dataservrar',[
  'Detta paket är ett verktygsbibliotek för Evolutions dataservrar som tillhandahåller bakgrundsfunktioner för åtkomst till data.',
  'Evolution är en integrerad svit för e-post, kalender, uppgifter och adressböcker från Novell, Inc.'
 ],'Corrected the mistranslated Evolution data servers.'),
 'libcodec2-1.2':('Codec2-bibliotek för körning',[
  'Digitalt tal för tvåvägsradio av nästa generation',
  'Codec2 är en ljudkodek särskilt utformad för att komprimera tal vid mycket låga bithastigheter för tillämpningar som digital talradio.',
  'Detta paket innehåller Codec2-biblioteket för körning.'
 ],'Corrected codec, bit-rate and voice terminology.'),
 'libfreerdp3-3':('Fritt bibliotek för Remote Desktop Protocol (kärnbibliotek)',[
  'FreeRDP är en fri klient- och serverimplementation av Remote Desktop Protocol (RDP).',
  'Detta paket innehåller det delade biblioteket med alla kärnfunktioner.'
 ],'Corrected free software wording and retained the protocol name.'),
 'libwinpr3-3':('Windows Portable Runtime-bibliotek',[
  'WinPR är ett avknoppat projekt från FreeRDP som syftar till att tillhandahålla en portabel implementation av viktiga delar av Windows API. Precis som FreeRDP ges WinPR ut under Apache-licensen. Till skillnad från Wine erbjuder WinPR ingen binär kompatibilitet och kräver inte att program byggs för Windows. I stället erbjuder WinPR API-kompatibilitet för program som riktar sig till miljöer utanför Windows. På Windows används det ursprungliga inbyggda API:t i stället för motsvarande WinPR-implementation, utan att koden som använder det behöver ändras.',
  'Detta paket innehåller det delade biblioteket WinPR.'
 ],'Corrected Wine, binary compatibility and native API wording.')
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
 write_json(ROOT/'DDTP-offline-priority-corrections-006.json',changed)
 print('Corrected',len(changed),'local drafts')
if __name__=='__main__':main()
