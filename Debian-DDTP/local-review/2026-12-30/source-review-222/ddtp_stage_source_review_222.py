#!/usr/bin/env python3
"""Stage directly source-compared Swedish DDTP revisions from checkpoint 222."""
import fcntl, hashlib, json, time
from ddtp_queue_correct_worker import candidate_sha
from ddtp_workbench_semantic_stage import ROOT, draft, stage, append

SOURCE=ROOT/'DDTP-source-review-222.json'
SOURCE_HASH='35c4ef39ad97e17a2f2f09dcfe81a3dc8cd5454d85994f007fbbec2c7a45775b'
REVIEW={'bwidget': ('utökade komponenter för Tcl/Tk', ['BWidget är en uppsättning högnivåkomponenter för Tcl/Tk. Den innehåller bland annat förloppsindikatorer, 3D-avdelare, olika hanterarkomponenter för toppnivåfönster, ramar, delade eller rullningsbara fönster, knapprutor, flikar och dialogrutor samt sammansatta komponenter som kombinationsrutor, stegrutor och trädkontroller.', 'BWidget är helt skrivet i Tcl och kräver därför inget kompilerat tilläggsbibliotek.'], 'Komponenttyper och avsaknad av kompilerat tillägg återges.'), 'ibus-anthy': ('anthy-motor för IBus', ['IBus är en intelligent inmatningsbuss. Det är ett nytt ramverk för inmatning i Linux. Det erbjuder ett fullfjädrat och användarvänligt gränssnitt för inmatningsmetoder. Det kan också hjälpa utvecklare att enkelt utveckla inmatningsmetoder.', 'IBus-Anthy är en inmatningsmetod (IM) för japanska som bygger på IBus.'], 'Ramverk, språk och relationen till IBus återges.'), 'fonts-adf-oldania': ('Oldania, typsnitt från Arkandis Digital Foundry', ['Detta är Oldania från Arkandis Digital Foundry, ett modernt gotiskt typsnitt.'], 'Typsnittsnamn och upphov återges.'), 'ktouch-data': ('datafiler för ktouch', ['Detta paket innehåller de arkitekturoberoende datafilerna för ktouch.', 'Detta paket ingår i KDE:s utbildningsmodul.'], 'Arkitekturoberoende och modultillhörighet återges.'), 'libidzebra-2.0-mod-safari': ('safari-filter för IDZebra (DBC)', ['IDZebra är en högpresterande, allmän motor för indexering och återvinning av strukturerad text. Den läser strukturerade poster i olika indataformat (t.ex. e-post, XML och MARC) och ger åtkomst till dem genom exakta booleska sökuttryck och relevansrankade fritextfrågor.', "Detta paket innehåller filtret 'safari'."], 'Format, söktyper och filternamn återges.'), 'gnome-network-displays': ('program för skärmsändning för GNOME', ['GNOME Network Displays låter dig strömma skärmbild och ljud till andra enheter via Wi-Fi med protokollen Miracast och Chromecast.', 'Observera att wpasupplicant eller iwd krävs.'], 'Protokoll och alternativa beroenden bevaras.'), 'i2pd': ('fullständig C++-implementation av en I2P-klient', ['I2P (Invisible Internet Protocol) är ett universellt anonymt nätverkslager. All kommunikation över I2P är anonym och totalsträckskrypterad. Deltagarna avslöjar inte sina verkliga IP-adresser.'], 'Protokollnamn och beskrivningens integritetsegenskaper återges.'), 'ifstat': ('övervakning av nätverksgränssnittens statistik', ['ifstat är ett verktyg som rapporterar nätverksgränssnittens bandbredd, på samma sätt som vmstat och iostat gör för andra systemräknare. Det kan övervaka lokala gränssnitt genom att läsa av kärnans räknare eller fjärrvärdars gränssnitt via SNMP.'], 'Lokala och fjärrbaserade mätningar skiljs åt.'), 'libpano13-3t64': ('bibliotek för panoramaverktyg', ['Detta paket innehåller biblioteket panoramatools. Det tillhandahåller grundläggande algoritmiska verktyg för att skapa, redigera och transformera många slags panoramabilder.'], 'Bibliotekets namn och funktioner återges.'), 'installation-birthday': ('få ett meddelande på systemets installationsdag', ['När du installerar detta paket firas systemets födelsedag varje år genom att ett meddelande automatiskt skickas till den lokala systemadministratören.', 'Installationsdatumet baseras på när systemet installerades, inte när detta paket installerades. E-postmeddelandet skickas via cron(8).'], 'Systemets och paketets installationsdatum skiljs åt.'), 'libsdl-pango1': ('textrendering med Pango i SDL-program (delat bibliotek)', ['SDL_pango är ett tillägg till Simple Directmedia Layer för att rendera text med biblioteket Pango. Användningsområdena liknar dem för SDL_ttf, men Pangos bättre motor för typsnittsval förbättrar rendering av internationaliserad text.', 'Detta paket innehåller det delade biblioteket för körning.'], 'Biblioteksnamn och skillnaden i typsnittsval bevaras.'), 'lighttpd-mod-deflate': ('modul för komprimering av HTTP-svar för lighttpd', ['Detta paket innehåller modulen deflate för lighttpd. Med modulen kan HTTP-svar komprimeras med zlib, brotli eller zstd om klienten stöder det.'], 'Komprimeringsformat och klientkrav bevaras.'), 'node-isobject': ('kontrollerar om värdet är ett objekt och varken en array eller null', ['Returnerar true om värdet är ett objekt och varken en array eller null.', 'Node.js är en händelsebaserad JavaScript-motor på serversidan.'], 'Returvärde och undantag bevaras.'), 'r-cran-bayesfm': ('Bayesiansk inferens för faktormodellering i GNU R', ['En samling metoder för Bayesiansk analys av olika faktormodeller. För närvarande ingår Bayesian Exploratory Factor Analysis (befa), en metod för dedicerad faktoranalys med stokastisk sökning efter faktorbelastningsmatrisens struktur. Antalet latenta faktorer och fördelningen av de manifesta variablerna på faktorerna är inte fastställda i förväg utan bestäms under MCMC-samplingen. Fler metoder kommer att ingå i framtida versioner av paketet.'], 'Metodnamn, latenta faktorer och MCMC-baserad bestämning återges.')}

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
