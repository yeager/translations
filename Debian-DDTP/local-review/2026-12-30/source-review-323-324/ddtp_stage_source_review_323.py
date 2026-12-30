#!/usr/bin/env python3
"""Stage directly source-compared Swedish DDTP revisions from checkpoint 323."""
import fcntl, hashlib, json, time
from ddtp_queue_correct_worker import candidate_sha
from ddtp_workbench_semantic_stage import ROOT, draft, stage, append

SOURCE=ROOT/'DDTP-source-review-323.json'
SOURCE_HASH='368a667688b6197b769c623c199947dc670430ee7099a37b0b95b277a539be9f'
REVIEW={'elpa-ats2-mode': ('Emacs-läge för programmeringsspråket ATS version 2', ['ATS2, även kallat ATS/Postiats, är ett programmeringsspråk med ett mycket uttrycksfullt typsystem som har sin grund i ramverket Applied Type System. ATS har bland annat beroende typer och linjära typer. Den nuvarande implementationen av ATS (ATS/Postiats) är själv skriven i ATS (ATS/Anairiats). Det kan vara lika effektivt som C/C++ och stöder en mängd programmeringsparadigm.', 'Detta paket innehåller Emacs-läget för ATS2.'], 'Compared type system, implementation and editor mode.'), 'elpa-elm-mode': ('Huvudläge i Emacs för redigering av Elm-källkod', ['Ett huvudläge i Emacs för redigering av Elm-källkod.'], 'Compared editor mode.'), 'libfuse3-dev': ('Filsystem i användarrymden (utveckling) (3.x-version)', ['Filesystem in Userspace (FUSE) är ett enkelt gränssnitt för användarrymdsprogram att exportera ett virtuellt filsystem till Linuxkärnan. Det syftar också till att tillhandahålla en säker metod för användare utan privilegier att skapa och montera egna filsystemsimplementationer.', 'Detta paket innehåller utvecklingsfilerna.'], 'Compared FUSE purpose and development files.'), 'erlang-dev': ('Utvecklingsbibliotek och huvudfiler för Erlang/OTP', ['Filerna för programutveckling i Erlang. De omfattar huvudfiler för alla program som ingår i Erlang/OTP-distributionen och bibliotek för C-gränssnittet.'], 'Compared headers and C interface libraries.'), 'fonts-smc-rachana': ('Rachana-typsnitt för malayalam', ['Detta paket tillhandahåller typsnittet Rachana för skriftsystemet malayalam, som främst används i delstaten Kerala. Typsnittet utvecklas av SMC-gemenskapen.'], 'Compared script and attribution.'), 'libxmp-dev': ('Bibliotek för återgivning av modulfiler – utvecklingsfiler', ['libxmp är ett bibliotek som är utformat för att tolka modulfiler och producera PCM-ljud. Det stöder över 90 format, däribland Protracker (MOD), Scream Tracker 3 (S3M), Fast Tracker II (XM) och Impulse Tracker (IT).', 'Detta paket innehåller de utvecklingsfiler som behövs för att bygga med libxmp.'], 'Compared formats and development files.'), 'lttng-tools': ('Styr- och hjälpprogram för LTTng', ['LTTng-projektet syftar till att tillhandahålla mycket effektiva spårningsverktyg för Linux. Dess spårare hjälper till att hitta prestandaproblem och felsöka problem som berör flera samtidiga processer och trådar. Spårning över flera system är också möjlig.', 'Detta paket tillhandahåller det enhetliga gränssnittet för att styra både LTTng-kärnspåraren och spåraren i användarrymden (UST).'], 'Compared tracing scope and UST.'), 'libabsl-dev': ('Utökningar av C++-standardbiblioteket (utvecklingsfiler)', ['Abseil är en samling C++-bibliotekskod med öppen källkod som är avsedd att komplettera C++-standardbiblioteket. Koden i Abseil-biblioteket är hämtad från Googles C++-kodbas och har testats och använts ingående i produktion. I vissa fall tillhandahåller Abseil delar som saknas i C++-standarden, i andra alternativ till standarden för särskilda behov.', 'Detta paket innehåller huvudfiler och andra data som behövs för att utveckla med Abseil.'], 'Compared library origin and development files.'), 'libgeo-ip-perl': ('Perl-gränssnitt till GeoIP-biblioteket', ['Geo::IP är en extern Perl-modul som tillhandahåller ett gränssnitt till GeoIP-biblioteket.', 'GeoIP är ett C-bibliotek som gör det möjligt att hitta vilket land en IP-adress eller ett värdnamn kommer från. Det använder en filbaserad databas med IP-block som nycklar och länder som värden. Databasen hanteras av GeoIP-bibliotekspaketet.'], 'Compared GeoIP interface and database.'), 'node-cli-cursor': ('Växla CLI-markören', ['Node.js-modul för att växla markören i kommandoradsgränssnittet. Markören återställs ordnat om processen avslutas.', 'Node.js är en händelsebaserad JavaScript-motor på serversidan.'], 'Compared cursor restoration and runtime.'), 'node-cli-width': ('Hämta fönsterbredden för standard ut', ['Node.js-modul för att hämta fönsterbredden för standard ut, med två reservlösningar, först tty och sedan ett standardvärde.', 'Node.js är en händelsebaserad JavaScript-motor på serversidan.'], 'Compared width fallback order.'), 'libluajit-5.1-dev': ('Förgrening av LuaJIT som underhålls av OpenResty (utvecklingsfiler)', ['Detta paket innehåller huvudfiler och ett statiskt länkbart bibliotek för LuaJIT.'], 'Compared development files.'), 'node-restore-cursor': ('Återställ CLI-markören ordnat vid avslut', ['Node.js-modul som gör att markören visas igen om processen kraschar, även om den hade dolts interaktivt.', 'Node.js är en händelsebaserad JavaScript-motor på serversidan.'], 'Compared crash restoration.'), 'node-run-async': ('Kör en funktion synkront eller asynkront', ['Node.js-modul för att köra en funktion antingen synkront eller asynkront enligt en rad vanliga mönster. Det är användbart för biblioteksförfattare som tar emot synkrona eller asynkrona funktioner som parameter. runAsync kör dem alltid som en asynkron metod och normaliserar de olika signaturerna.', 'Node.js är en händelsebaserad JavaScript-motor på serversidan.'], 'Compared sync and async signatures.')}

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
