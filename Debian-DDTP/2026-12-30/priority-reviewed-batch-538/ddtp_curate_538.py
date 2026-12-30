#!/usr/bin/env python3
"""Source-compared Swedish corrections for held batch 538."""
import json,textwrap
from pathlib import Path
from ddtp_send_parallel import validate
from ddtp_queue_correct_worker import sha,candidate_sha
from ddtp_structure_gate import structure_issues
from ddtp_autonomous_intake import write_json
ROOT=Path(__file__).resolve().parent
TEXT={
 'python3-openid':('Python3 OpenID-paket för moderna servrar och konsumenter',[
 'Detta är en uppsättning Python-paket som ger stöd för att använda det decentraliserade identitetssystemet OpenID i ditt program.']),
 'mcomix':('GTK+-bildvisare för serietidningar',[
 'MComix är en användarvänlig och anpassningsbar bildvisare. Den är särskilt utformad för att visa serietidningar men fungerar också som en allmän bildvisare. Den läser bilder i ZIP-, RAR-, 7Zip- och tar-arkiv samt enskilda bildfiler. Den är skriven i Python, använder GTK+ via PyGObject-bindningarna och körs på både Linux och Windows.',
 'MComix är en avknoppning av projektet Comix och syftar till att rätta fel och förbättra stabiliteten efter att utvecklingen av Comix avstannade i slutet av 2009.']),
 'libvigraimpex11':('C++-bibliotek för datorseende',[
 'Vision with Generic Algorithms (VIGRA) är ett bibliotek för datorseende med tonvikt på flexibla algoritmer, eftersom algoritmerna utgör områdets främsta kunnande. Biblioteket byggdes därför med generisk programmering enligt den metod som Stepanov och Musser introducerade och som illustreras av C++ Standard Template Library. Genom att skriva några adaptrar (bilditeratorer och åtkomstfunktioner) kan du använda VIGRA:s algoritmer på dina datastrukturer i din egen miljö.']),
 'libgd-dev':('GD Graphics Library (utvecklingsversion)',[
 'GD är ett grafikbibliotek. Det låter din kod snabbt rita bilder med linjer, bågar, text och flera färger, klippa och klistra från andra bilder, fylla sammanhängande områden och skriva resultatet till en PNG-fil. Detta är särskilt användbart i webbprogram, där PNG är ett av de format som de flesta webbläsare godtar för inbäddade bilder.',
 'Detta är bibliotekets fullständiga utvecklingsversion.']),
 'libcomedi0t64':('Bibliotek för Comedi',[
 'Comedilib är ett bibliotek för att använda Comedi, ett drivrutinsgränssnitt för datainsamlingsutrustning. Comedi stöder ett brett utbud av ISA- och PCI-enheter med analog-till-digital- och digital-till-analog-omvandlare, digital in- och utmatning, räknare och timers. En fullständig lista över enheter som stöds finns i dokumentationen för libcomedi-dev.',
 'Paketet innehåller det delade biblioteket i Comedilib. I allmänhet installeras paketet automatiskt som beroende för program eller andra bibliotekspaket.',
 'För att kunna använda paketet effektivt behöver du ha kompilerat och installerat Comedis kärnmoduler. Källkoden för Comedi finns i paketet comedi-source, som också innehåller instruktioner för hur modulerna kompileras och installeras.']),
 'libdbd-mariadb-perl':('Perl5-databasgränssnitt för MariaDB/MySQL',[
 'DBD::MariaDB är en drivrutin för Perl5 Database Interface för databaserna MariaDB och MySQL. Med andra ord är DBD::MariaDB ett gränssnitt mellan programmeringsspråket Perl och det programmeringsgränssnitt för MariaDB/MySQL som följer med de relationella databashanteringssystemen MariaDB/MySQL. De flesta funktioner som detta programmeringsgränssnitt tillhandahåller stöds.',
 'DBD::MariaDB är en avknoppning av DBD::mysql (libdbd-mysql-perl) med förbättrad MariaDB-kompatibilitet, stöd för Perl Unicode och vissa säkerhetsrelaterade felrättningar, vilket sker på bekostnad av fullständig bakåtkompatibilitet.'])
}
def main():
 rows=json.loads((ROOT/'DDTP-archive-yeager-reviewed-538.json').read_text())
 assert {r['package'] for r in rows}==set(TEXT)
 out=[]
 for r in rows:
  short,paras=TEXT[r['package']]
  assert sha(r['original_short'],r['original_long'])==r['source_sha256']
  long='\n .\n'.join(textwrap.fill(p,75,initial_indent=' ',subsequent_indent=' ',break_on_hyphens=False) for p in paras)
  item=dict(r,candidate_short=short,candidate_long=long,language_checked=True,second_pass_checked=True,
    review_stage='yeager_local',review_note='Assistant source comparison and Swedish terminology correction. No human attestation.')
  validate(item)
  assert not structure_issues(r['original_long'],long),(r['package'],structure_issues(r['original_long'],long))
  assert candidate_sha(item)!=candidate_sha(r)
  out.append(item)
 write_json(ROOT/'DDTP-ranked-curated-538.json',out)
 print('Source-compared corrections:',len(out))
if __name__=='__main__':main()
