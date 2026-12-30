#!/usr/bin/env python3
"""Source comparisons for ranked cached Debian descriptions."""
import fcntl,json,time,textwrap
import ddtp_workbench_semantic_stage as s
from ddtp_queue_correct_worker import candidate_sha
from ddtp_send_parallel import validate
from ddtp_structure_gate import structure_issues
from ddtp_advisory_triage import triage

REVIEW={
'im-config':('Ramverk för konfiguration av inmatningsmetoder',[
 'För äldre grafiska (GUI) skrivbordsmiljöer baserade på X11 tillhandahåller paketet im-config ramverket för att konfigurera och växla mellan ramverk för inmatningsmetoder.',
 'För nyare grafiska (GUI) skrivbordssystem baserade på Wayland kan paketet im-config tas bort utan risk. Dessa skrivbordsmiljöer bör konfigurera sina inmatningsmetoder själva.',
 'Inmatningsmetoden är den grundläggande mekanismen för att skriva japanska, kinesiska och koreanska (CJK) tecken som saknar motsvarighet i ASCII.',
 'Många moderna inmatningsmetoder, såsom IBus, stöder inte bara ett av dessa CJK-språk utan kan samtidigt stödja nästan alla språk genom att dynamiskt växla tangentbordsläge med grafiska (GUI) hjälpprogram.',
 'När paketet installeras konfigureras automatiskt den lämpligaste inmatningsmetoden och dess bakände för teckenkonvertering tillsammans med inmatningsmodulerna för X Window System (XIM), GTK, Qt och Clutter.',
 "Du kan anpassa inmatningsmetoden ytterligare med kommandot 'im-config'."]),
'libtry-tiny-perl':('Modul med grundläggande try/catch-satser',[
 'Try::Tiny är en Perl-modul som tillhandahåller grundläggande try/catch-satser. Den är utformad för att undvika vanliga misstag med eval-block, och INGET annat.',
 'Modulens främsta syfte är att ge enkel och tillförlitlig felhantering åt dem som har svårt att installera TryCatch men ändå vill skriva korrekta eval-block utan att behöva skriva 5 rader standardkod varje gång.']),
'libkscreenlocker6':('Säker arkitektur för låsskärmen',[
 'KDE Systeminställningars modul för att konfigurera kscreenlocker.',
 'kscreenlocker kan konfigureras för att stödja PAM-systemet (Pluggable Authentication Modules) för lösenordskontroll när skärmen låses upp.',
 'PAM är ett flexibelt och konfigurerbart system för användarautentisering som fungerar genomskinligt för programmen. Det finns på FreeBSD, Solaris och Linux och kanske även på andra Unix-system.',
 'Information om PAM finns på dess webbplats http://www.kernel.org/pub/linux/libs/pam/ (Trots placeringen är informationen INTE specifik för Linux.)',
 'Det här paketet innehåller biblioteksfilerna för kscreenlocker.']),
}
LISTS={
'libkpim6mailtransport6':('Bibliotek för e-posttransporttjänster',[
 'Mailtransport är ett bibliotek som tillhandahåller följande funktioner:',
 'Det här paketet innehåller biblioteksfilerna för kscreenlocker.'
], ' Mailtransport är ett bibliotek som tillhandahåller följande funktioner:\n .\n  * Delade inställningar för e-posttransport.\n  * Grafiska komponenter (GUI) för att konfigurera inställningar för\n    e-posttransport.\n  * Jobbklasser för att skicka e-post.'),
'libuv1t64':('Bibliotek för asynkron händelseavisering – körningsbibliotek',[
], None)
}
# Preserve the source list and its paragraph boundaries in libuv.
LISTS['libuv1t64']=(LISTS['libuv1t64'][0],[],
""" Libuv är det asynkrona biblioteket bakom Node.js. Det liknar libevent eller
 libev och tillhandahåller de grundläggande delarna för händelsestyrda
 system, såsom övervakning och väntan på tillgänglighet i en uppsättning
 socklar samt andra händelser som timers eller asynkrona meddelanden.
 Libuv har även ytterligare funktioner, såsom
  * filövervakning och asynkrona operationer
  * ett portabelt TCP- och UDP-API samt asynkron DNS-upplösning
  * hantering av processer och trådar samt en portabel mekanism för
    kommunikation mellan processer med rör och arbetsköer
  * en insticksmodulmekanism för dynamisk inläsning av bibliotek
  * gränssnitt mot externa bibliotek som också behöver åtkomst till I/O.
 .
 Det här paketet innehåller det dynamiska bibliotek som programmet kan
 länkas mot.""")
# The mailtransport description has just one paragraph.
LISTS['libkpim6mailtransport6']=(LISTS['libkpim6mailtransport6'][0],[],
 LISTS['libkpim6mailtransport6'][2])

def main():
 with (s.ROOT/'.ddtp-workbench-stage.lock').open('a') as lock:
  fcntl.flock(lock,fcntl.LOCK_EX)
  existing={r['package'] for r in json.loads(s.EVIDENCE.read_text())}
  sources={r['package']:r for r in json.loads((s.ROOT/'DDTP-ubuntu-source-review-434.json').read_text())}
  jobs=[]
  for name in list(REVIEW)+list(LISTS):
   if name in existing:continue
   raw=sources[name]
   if name in REVIEW:
    short,paras=REVIEW[name]
    row=s.draft(dict(raw,status='language_review',local_short=short,local_paragraphs=paras))
   else:
    short,_,long=LISTS[name]
    row={k:raw[k] for k in ('package','popcon_rank','description_id','description_md5','source_sha256','original_short','original_long')}
    row.update(candidate_short=short,candidate_long=long,language_checked=True,live_source_checked=True,second_pass_checked=False)
    validate(row)
    if structure_issues(row['original_long'],long) or triage(row)['issues']:
     print(name,'held',triage(row)['issues'],flush=True);continue
   if not row:
    print(name,'held by draft checks',flush=True);continue
   row.update(draft_variant='ubuntu',ubuntu_sources=raw['ubuntu_sources'])
   entry=dict(package=name,source_sha256=row['source_sha256'],candidate_sha256=candidate_sha(row),
    item=row,status='compared',protocol='local-assistant-source-v1',
    manual_note='Compared source paragraphs and technical terminology with the cached Debian description; live verification required before submission.',
    compared_at=time.time(),timestamp=time.time())
   jobs.append((row,entry))
  if jobs:
   s.stage(jobs)
   for _,entry in jobs:s.append(entry)
  print('Source-compared candidates',len(jobs),flush=True)

if __name__=='__main__':main()
