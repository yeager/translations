#!/usr/bin/env python3
"""Stage directly source-compared Swedish DDTP revisions from checkpoint 213."""
import fcntl, hashlib, json, time
from ddtp_queue_correct_worker import candidate_sha
from ddtp_workbench_semantic_stage import ROOT, draft, stage, append

SOURCE=ROOT/'DDTP-source-review-213.json'
SOURCE_HASH='83cbbaa7bad4fc0187375e6a5e52897581be135335b536d22bf826b09b5f4009'
# Short text, paragraph translations, and the source comparison.
REVIEW={
 'python3-arcus': (
  'meddelandekö för Cura baserad på protobuf (Python-bindningar)',
  ['Biblioteket innehåller C++-kod och Python3-bindningar för att skapa en sockel i en tråd och använda sockeln för att skicka och ta emot meddelanden baserade på biblioteket Protocol Buffers. Det är utformat för att underlätta kommunikationen mellan Cura och dess bakände samt liknande kod. Detta paket innehåller Python 3-bindningarna.'],
  'Sockel, tråd, Protocol Buffers, Cura och Python-versionerna återges.'),
 'r-cran-ggstats': (
  'utökning av ggplot2 för statistiska diagram',
  ['Tillhandahåller ny statistik, nya geometrier och nya positioner för ggplot2 samt en samling funktioner som underlättar skapandet av statistiska diagram.'],
  'ggplot2 och de tre typerna av tillägg är bevarade.'),
 'r-cran-labelled': (
  'bearbetning av etiketterade data',
  ['Arbeta med etiketterade data som importerats från SPSS eller Stata med haven eller foreign. Paketet tillhandahåller funktioner för att hantera klasserna haven_labelled och haven_labelled_spss som införts av paketet haven.'],
  'Paketnamnen och de båda klassidentifierarna är oförändrade.'),
 'r-cran-paramhelpers': (
  'hjälpfunktioner för parametrar vid svartlådeoptimering och maskininlärning',
  ['Funktioner för parameterbeskrivningar och operationer inom svartlådeoptimering, trimning och maskininlärning. Parametrar kan beskrivas med typ, begränsningar och standardvärden, kombineras till parameteruppsättningar och i allmänhet programmeras med. Ett OptPath-objekt för att logga funktionsutvärderingar ingår också.'],
  'Parametertyper, begränsningar, standardvärden och OptPath återges.'),
 'r-cran-rgenoud': (
  'genetisk optimering med hjälp av derivator i R',
  ['Detta GNU R-paket tillhandahåller en genetisk algoritm tillsammans med en derivatbaserad optimerare.'],
  'Både den genetiska algoritmen och derivatoptimeraren återges.'),
 'r-cran-rstan': (
  'R-gränssnitt till Stan',
  ['R-funktioner för användare gör det möjligt att tolka, kompilera, testa, skatta och analysera Stan-modeller via Stan-biblioteket med enbart headerfiler i paketet StanHeaders. Stan-projektet utvecklar ett probabilistiskt programspråk som implementerar fullständig Bayesiansk statistisk inferens med Markov Chain Monte Carlo, approximativ Bayesiansk inferens med variational-approximation och eventuellt penaliserad maximum likelihood-skattning med optimering. I alla tre fallen används automatisk differentiering för att snabbt och exakt beräkna gradienter utan att användaren behöver härleda de partiella derivatorna.'],
  'StanHeaders, Markov Chain Monte Carlo, de tre skattningsmetoderna och automatisk differentiering återges.'),
 'r-cran-sendmailr': (
  'skicka e-post med R',
  ['Paketet innehåller en enkel SMTP-klient med få beroenden som ger en portabel lösning för att skicka e-post från R, inklusive filbilagor och inbäddade HTML-rapporter. SMTP-autentisering och SSL/STARTTLS implementeras med curl.'],
  'SMTP, SSL/STARTTLS, curl och bilagor är bevarade.'),
 'firefox-esr-l10n-bs': (
  'bosniskt språkpaket för Firefox ESR',
  ['Firefox ESR är en kraftfull, utbyggbar webbläsare med stöd för modern webbapplikationsteknik.',
   'Detta paket innehåller lokaliseringen av Firefox ESR till bosniska.'],
  'Bosniska och Firefox ESR återges.'),
 'live-tools': (
  'ytterligare komponenter för Live-system',
  ['Debian Live-projektet underhåller komponenterna för att bygga Debianbaserade Live-system och själva de officiella Debian Live-avbildningarna.',
   'live-tools innehåller ytterligare komponenter för Live-system.'],
  'Debian Live, avbildningarna och paketnamnet live-tools återges.'),
 'firefox-esr-l10n-kk': (
  'kazakiskt språkpaket för Firefox ESR',
  ['Firefox ESR är en kraftfull, utbyggbar webbläsare med stöd för modern webbapplikationsteknik.',
   'Detta paket innehåller lokaliseringen av Firefox ESR till kazakiska.'],
  'Kazakiska och Firefox ESR återges.'),
 'firefox-esr-l10n-km': (
  'khmeriskt språkpaket för Firefox ESR',
  ['Firefox ESR är en kraftfull, utbyggbar webbläsare med stöd för modern webbapplikationsteknik.',
   'Detta paket innehåller lokaliseringen av Firefox ESR till khmer.'],
  'Khmer och Firefox ESR återges.'),
 'firefox-esr-l10n-kn': (
  'kannadiskt språkpaket för Firefox ESR',
  ['Firefox ESR är en kraftfull, utbyggbar webbläsare med stöd för modern webbapplikationsteknik.',
   'Detta paket innehåller lokaliseringen av Firefox ESR till kannada.'],
  'Kannada och Firefox ESR återges.'),
 'monopd': (
  'nätverksserver för Monopol-liknande spel',
  ['monopd är en särskild spelserverdemon för brädspel som liknar Monopol. Klienter som gtkAtlantic ansluter till servern, som hanterar spelet. Du behöver bara installera servern om du vill använda någon av klienterna offline eller spela egna speltyper.',
   'De brädspel som stöds för närvarande är Monopoly(R) och Atlantic, en variant av Monopoly(R).'],
  'Serverns och klienternas roller, installationsvillkoret och de två spelen återges.'),
 'firefox-esr-l10n-ne-np': (
  'nepalesiskt språkpaket för Firefox ESR (Nepal)',
  ['Firefox ESR är en kraftfull, utbyggbar webbläsare med stöd för modern webbapplikationsteknik.',
   'Detta paket innehåller lokaliseringen av Firefox ESR till nepalesiska (Nepal).'],
  'Nepalesiska, Nepal och Firefox ESR återges.'),
}
def main():
 if hashlib.sha256(SOURCE.read_bytes()).hexdigest()!=SOURCE_HASH:
  raise ValueError('Reviewed snapshot changed')
 with (ROOT/'.ddtp-workbench-stage.lock').open('a') as lock:
  fcntl.flock(lock,fcntl.LOCK_EX)
  staged={r['package'] for r in json.loads((ROOT/'DDTP-separate-language-reviews.json').read_text())}
  jobs=[]
  for raw in json.loads(SOURCE.read_text()):
   name=raw['package']
   if name not in REVIEW or name in staged:continue
   short,paragraphs,note=REVIEW[name]
   row=draft(dict(raw,local_short=short,local_paragraphs=paragraphs))
   if not row:
    print(name,'held by draft checks',flush=True)
    continue
   entry=dict(package=name,source_sha256=row['source_sha256'],candidate_sha256=candidate_sha(row),
      item=row,status='compared',protocol='local-assistant-source-v1',
      manual_note='Assistentens direkta källjämförelse. '+note,
      compared_at=time.time(),timestamp=time.time())
   jobs.append((row,entry))
  if jobs:
   stage(jobs)
   for _,entry in jobs:append(entry)
  print('Source-compared candidates processed',len(jobs),flush=True)

if __name__=='__main__':main()
