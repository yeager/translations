#!/usr/bin/env python3
"""Stage directly source-compared Swedish DDTP revisions from checkpoint 404."""
import fcntl, hashlib, json, time
from ddtp_queue_correct_worker import candidate_sha
from ddtp_workbench_semantic_stage import ROOT, draft, stage, append

SOURCE=ROOT/'DDTP-source-review-404.json'
SOURCE_HASH='76b56f2904ae70d9bc5d9495a505eba032ed051af582a74329547aa936d3908d'
REVIEW={'ruby-actionmailer': ('Ramverk för att skriva och leverera e-post (del av Rails)', ['Action Mailer är ett ramverk för att arbeta med e-post i Rails. Skriv, leverera och testa e-post med det välbekanta styrenhets- och vymönstret. Det har förstklassigt stöd för flerdelad e-post och bilagor.'], 'Compared email composition and attachments.'), 'ruby-net-ldap': ('LDAP-klientbibliotek för Ruby', ['Net::LDAP är ett LDAP-stödbibliotek skrivet helt i Ruby. Det stöder alla LDAP-klientfunktioner och en delmängd av serverfunktionerna.'], 'Compared client and server support.'), 'python3-pulp': ('Modellerare för linjär programmering – Python 3.x', ['PuLP är ett verktyg för att modellera linjära problem, skrivet i Python. PuLP kan skapa MPS- eller LP-filer och anropa GLPK, COIN CLP/CBC, CPLEX och GUROBI för att lösa linjära problem.', 'Detta paket innehåller modulen för Python 3.x.'], 'Compared solver names and file formats.'), 'python3-yaswfp': ('Ännu en SWF-tolk (Python 3)', ['Detta paket innehåller Python-modulen Yet Another SWF Parser. Den kan användas som kommandoradsprogram eller som modul.', 'Detta paket installerar biblioteket för Python 3.'], 'Compared command and module uses.'), 'rhythmbox-plugin-alternative-toolbar': ('Förbättrade uppspelningskontroller och gränssnitt för Rhythmbox', ['Denna insticksmodul ger Rhythmbox ett nytt grafiskt gränssnitt. Nya uppspelningskontroller tillhandahålls och ändras dynamiskt efter användarens val eller vid byte av skrivbordsmiljö.', 'Ett rubrikradsgränssnitt baserat på GNOME Shell finns och integrerar Rhythmbox med andra nya GNOME-baserade program.', 'För skrivbordsmiljöer som inte stöder rubrikrader används ett kompakt verktygsfält med uppspelningskontroller som ger Rhythmbox ett elegant nytt gränssnitt.', 'Nya funktioner för musikstyrning tillhandahålls, däribland sökning i musikspår med tangentbordet och upprepning av ett spår.', 'Sidopanelen har fått en ny visuell utformning med nya ikoner och ett gränssnitt som integrerar Rhythmbox med andra GNOME-program.', 'Fönstret för insticksmoduler har gjorts om för att ge ett enhetligt utseende med de senaste GTK-3-baserade programmen.'], 'Compared toolbar variants and playback features.'), 'ruby-treetop': ('Ruby-baserat DSL för texttolkning och tolkning', ['Treetop är ett språk för att beskriva språk. Det tillhandahåller en Ruby-implementation av ett eget språk baserat på grammatik för tolkningsuttryck (PEG).', 'Detta paket tillhandahåller Ruby-implementationen av biblioteket treetop.'], 'Compared PEG and Ruby implementation.'), 'uhubctl': ('Styr USB-hubbens strömförsörjning per port', ['Verktyg för att styra USB-strömförsörjning per port på smarta USB-hubbar. En smart hubb definieras här som en som kan slå av och på strömmen per port.', 'Den ursprungliga idén till koden inspirerades av hub-ctrl.c av Niibe Yutaka: http://www.gniibe.org/development/ac-power-control-by-USB-hub'], 'Compared per-port control and source URL.'), 'xcur2png': ('Program för att konvertera X-markörer till PNG-bilder', ['xcur2png låter dig konvertera en X-markör till en PNG-bild och skapa en konfigurationsfil som kan återanvändas av andra program som xcursorgen.'], 'Compared PNG and configuration output.'), 'thunderbird-l10n-ca': ('Språkpaket för katalanska/valencianska för Thunderbird', ['Thunderbird är en e-postklient som får distribueras fritt. Målet med Thunderbird är att skapa ett fristående e-postprogram för flera plattformar med gränssnittsspråket XUL.', 'Detta paket innehåller lokaliseringen av Thunderbird till katalanska/valencianska.'], 'Compared XUL and language variant.'), 'tuned-utils': ('Olika verktyg för tuned', ['Paketet tuned innehåller en bakgrundstjänst som dynamiskt justerar systeminställningar. Den gör det genom att regelbundet övervaka användningen av flera systemkomponenter. Beroende på användningen förs komponenterna sedan till lägen med lägre eller högre energibesparing. För närvarande har endast Ethernet-nätverksenheter och ATA-hårddiskar implementerats.', 'Detta paket innehåller verktyg som hjälper dig att finjustera och felsöka systemet samt hantera tuned-profiler.'], 'Compared monitoring and supported devices.'), 'fonts-culmus': ('Hebreiska OpenType- och TrueType-typsnitt', ['14 hebreiska typsnittsfamiljer av olika traditionella och moderna typsnitt.', 'Dessa familjer tillhandahåller ett grundläggande urval av ett antikvatypsnitt (Frank Ruehl), ett linjärtypsnitt (Nachlieli) och ett typsnitt med fast bredd (Miriam Mono). Andra som ingår är Aharoni, David, Drugulin, Ellinia, Hadasim, Keter YG, Miriam, Nachlieli, Shofar, Simple, Stam Ashkenaz, Stam Sefarad och Yehuda.', 'Caladings med olika former ingår också.', 'Paketet fonts-culmus-fancy innehåller en utökad del av typsnittssamlingen.'], 'Compared family count, names and extended package.'), 'freeradius-redis': ('Redis-modul för FreeRADIUS-servern', ['Denna modul krävs för att FreeRADIUS-servern ska kunna komma åt Redis-databaser.'], 'Compared Redis integration.'), 'freetuxtv': ('Spelare för internettelevision och radio', ['FreetuxTV är en mediaspelare för att titta på och spela in TV på en dator. Den ger åtkomst till en stor och växande databas med kostnadsfria WebTV-, WebRadio- och WebCam-kanaler på fler än 20 språk samt TV-tjänster som internetleverantörer erbjuder sina abonnenter.', 'Det använder VLC för sina multimediakodekar.'], 'Compared media services and VLC.')}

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
   row=draft(dict(raw,status="language_review",local_short=short,local_paragraphs=paragraphs))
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
