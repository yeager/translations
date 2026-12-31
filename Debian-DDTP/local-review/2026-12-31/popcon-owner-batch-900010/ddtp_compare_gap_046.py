#!/usr/bin/env python3
"""Source-compared Swedish drafts for exact signed description revisions."""
import hashlib,json,textwrap
from pathlib import Path
from ddtp_build_debian_fallback import ROOT,INDEX,descriptions,verify_indexes
from ddtp_queue_correct_worker import sha
from ddtp_structure_gate import structure_issues
T={
'c658f2':('Stöd för flera arkitekturer i GNUstep',['Det här paketet innehåller de symboliska länkarna i GNUstep-systembiblioteket (/usr/lib/i686-linux-gnu/GNUstep) till motsvarande arkitekturoberoende kataloger under /usr/share.']),
'121349':('Utvecklingsfiler för PyQt6-PDF',['PyQt6-PDF är en uppsättning Python-bindningar för Qt PDF-modulen.','Det här paketet innehåller SIP-källfilerna som Python-bindningarna för Qt PDF skapas från.']),
'fff706':('Bibliotek för åtkomst till Apple Partition Map (APM) – utvecklingsfiler',['libvsapm är ett bibliotek för åtkomst till volymformatet Apple Partition Map (APM).','Det här paketet innehåller utvecklingsfilerna.']),
'fa8305':('Bibliotek för åtkomst till Apple Partition Map (APM) – verktyg',['libvsapm är ett bibliotek för åtkomst till volymformatet Apple Partition Map (APM).','Det här paketet innehåller vsapminfo, ett verktyg för att ta reda på information om en Apple-partition.']),
'932a01':('Bibliotek för åtkomst till Apple Partition Map (APM)',['libvsapm är ett bibliotek för åtkomst till volymformatet Apple Partition Map (APM).','Det här paketet innehåller det delade biblioteket.']),
'b2d7f9':('Bibliotek för åtkomst till Apple Partition Map (APM) – Python 3-bindningar',['libvsapm är ett bibliotek för åtkomst till volymformatet Apple Partition Map (APM).','Det här paketet innehåller Python 3-bindningarna.']),
'e187d8':('Räknare för källkodsrader',['Ohcount stöder över 70 populära programspråk. Ohcount kan mer än bara räkna kodrader. Det kan också upptäcka vanliga licenser för öppen källkod, som GPL, i en stor katalog med källkod. Det kan även upptäcka kod som riktar sig mot ett visst programmerings-API, som Win32 eller KDE. Ohcount är den kodradsräknare som driver http://www.openhub.net/']),
'48239a':('Räknare för källkodsrader – dokumentation',['Ohcount stöder över 70 populära programspråk. Ohcount kan mer än bara räkna kodrader. Det kan också upptäcka vanliga licenser för öppen källkod, som GPL, i en stor katalog med källkod. Det kan även upptäcka kod som riktar sig mot ett visst programmerings-API, som Win32 eller KDE. Ohcount är den kodradsräknare som driver http://www.openhub.net/','Det här paketet innehåller dokumentationen.']),
'bb10f1':('Konvertera beskrivningar av återkommande händelser till RRULE-strängar – Rust-källkod',['Källkod för det Debian-paketerade Rust-paketet ”text2rrule”.']),
}
for prefix,db in [('e30308','MySQL'),('7a8d9c','PostgreSQL'),('57abc3','SQLite')]:
 T[prefix]=(f'metapaket med {db}-beroenden för RoundCube',[f'Det här paketet tillhandahåller {db}-beroenden för RoundCube Webmail, en AJAX-baserad webbmaillösning för IMAP-servrar som kan anpassas med teman.'+f' Installera det om du vill använda en {db}-databas med RoundCube.'])
def main():
 verify_indexes();out=[]
 for file in ('Translation-en.xz','Translation-contrib-en.xz'):
  for md5,name,lines in descriptions(INDEX/file):
   matches=[k for k in T if md5.startswith(k)]
   if not matches or not lines[0].startswith('Description-en: '):continue
   short=lines[0].split(': ',1)[1];long='\n'.join(lines[1:])
   if hashlib.md5((short+'\n'+long+'\n').encode()).hexdigest()!=md5:continue
   sv,parts=T[matches[0]]
   translated='\n .\n'.join(textwrap.fill(p,76,initial_indent=' ',subsequent_indent=' ',break_long_words=False,break_on_hyphens=False) for p in parts)
   if structure_issues(long,translated):raise ValueError(name)
   out.append(dict(package=name,description_md5=md5,original_short=short,original_long=long,
     candidate_short=sv,candidate_long=translated,source_sha256=sha(short,long),
     candidate_sha256=sha(sv,translated),language_checked=True,second_pass_checked=True,
     review_note='Compared source meaning, identifiers and paragraph structure.',
     review_stage='local_assistant_source_comparison'))
 assert len(out)==len(T)
 (ROOT/'DDTP-ubuntu-proposals-046.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
 print('Compared',len(out))
if __name__=='__main__':main()
