#!/usr/bin/env python3
"""Stage directly source-compared Swedish DDTP revisions from checkpoint 257."""
import fcntl, hashlib, json, time
from ddtp_queue_correct_worker import candidate_sha
from ddtp_workbench_semantic_stage import ROOT, draft, stage, append

SOURCE=ROOT/'DDTP-source-review-257.json'
SOURCE_HASH='328d35f70abc59580a7ea12b56c0bb5834a2cf80fa5768237da7c86dd7820789'
REVIEW={'python3-jaconv': ('konverterare mellan hiragana, katakana, hankaku och zenkaku', ['jaconv (Japanese Converter) konverterar mellan hiragana, katakana, hankaku (halvbreddstecken) och zenkaku (helbreddstecken).'], 'De fyra japanska teckentyperna återges.'), 'cronic': ('Bash-skript som förhindrar överflödiga brev från cron-jobb', ['Cronic är ett litet omslutande skalskript för cron-jobb som gör att cron bara skickar e-post när ett fel har inträffat. Cronic definierar ett fel som felutmatning utöver spårningsutmatning eller en returkod som inte är noll.'], 'Båda felvillkoren och e-postbeteendet återges.'), 'python3-cclib': ('tolkar och algoritmer för beräkningskemi (Python 3-modul)', ['Ett Python-bibliotek som tillhandahåller tolkar för loggfiler från beräkningskemi. Det tillhandahåller också en plattform för att implementera algoritmer oberoende av paket.', 'Detta paket innehåller Python 3-modulen.'], 'Loggfiler, paketoberoende algoritmer och Python-versionen återges.'), 'python3-oslo.serialization': ('verktyg för serialisering, särskilt JSON – Python 3.x', ['Biblioteket oslo.serialization innehåller verktyg för serialisering, särskilt för arbete med JSON.', 'Detta paket innehåller Python 3.x-modulen.'], 'Serialisering och JSON återges.'), 'fonts-tlwg-kinnari-ttf': ('thailändskt TrueType-typsnitt Kinnari', ['Detta paket tillhandahåller det thailändska typsnittet Kinnari, med kodnamnet ”NF1”, från National Font Project i TrueType-format.', 'Typsnittet har Times-kompatibla thailändska glyfer som traditionellt används i skolböcker och officiella dokument.'], 'NF1, TrueType och typsnittets användning återges.'), 'webext-browserpass': ('webbläsartillägg för lösenordshanteraren pass', ['webext-browserpass är ett tillägg för Firefox/Chromium för lösenordshanteraren pass. Det hämtar dina dekrypterade lösenord för den aktuella domänen och låter dig fylla i inloggningsformulär automatiskt samt kopiera lösenord till urklipp. Om du har flera inloggningar för den aktuella webbplatsen visar tillägget en lista med användarnamn att välja bland.'], 'Webbläsare, pass och funktionerna för formulär och urklipp återges.'), 'highlight-common': ('konverterare från källkod till formaterad text (arkitekturoberoende filer)', ['Ett verktyg som konverterar källkod till HTML, XHTML, RTF, LaTeX, TeX, SVG, XML eller terminalens escape-sekvenser med syntaxmarkering. Det stöder flera programmerings- och märkspråk. Språkbeskrivningar kan konfigureras och stöder reguljära uttryck. Verktyget kan dra in och formatera om text. Det är enkelt att skapa nya språkdefinitioner och färgteman.', 'Detta är de arkitekturoberoende filerna.'], 'Utdataformat, språkdefinitioner och arkitekturoberoende återges.'), 'cpp-i686-linux-gnu': ('GNU C-förprocessor (cpp) för i386-arkitekturen', ['GNU:s C-förprocessor är en makroprocessor som GNU:s C-kompilator använder automatiskt för att omvandla program före själva kompileringen.', 'Detta paket har skilts från gcc för dem som behöver förprocessorn men inte korskkompilatorn för i386-arkitekturen.', 'Detta är ett beroendepaket som tillhandahåller standardversionen av GNU:s C-förprocessor för i386-arkitekturen.'], 'Förprocessorns roll, gcc och i386 återges.'), 'libjs-raphael': ('JavaScript-bibliotek för vektorgrafik', ['Raphael är ett litet JavaScript-bibliotek som ska förenkla arbetet med vektorgrafik på webben. Om du exempelvis vill skapa ett eget diagram eller en komponent för att beskära och rotera bilder kan du enkelt göra det med detta bibliotek.', 'Raphael använder W3C:s SVG-rekommendation och VML som grund för att skapa grafik. Det innebär att varje grafiskt objekt du skapar också är ett DOM-objekt, så att du kan koppla JavaScript-händelsehanterare till det eller ändra det senare. Raphaels mål är att tillhandahålla en adapter som gör det enkelt att rita vektorgrafik som fungerar i olika webbläsare.'], 'SVG, VML, DOM och webbläsarkompatibilitet återges.'), 'liblua5.4-dev': ('utvecklingsfiler för språket Lua version 5.4', ['Lua är ett kraftfullt, lättviktigt programspråk utformat för att utöka program. Språkmotorn är tillgänglig som ett bibliotek med ett C-API som låter program utbyta data med Lua-program och utöka Lua med C-funktioner. Lua används också som ett fristående språk för allmänna ändamål med den enkla medföljande kommandoradstolken.', 'Detta paket innehåller utvecklingsresurser för Lua-biblioteket. Installera det om du utvecklar program som använder Luas C-API.', 'Detta paket innehåller också den officiella handboken för språket Lua och dess C-API.'], 'C-API, kommandoradstolk och handbok återges.'), 'libpe-rules51': ('regelbibliotek för klusterresurshanterarens Policy Engine', ['I sin kärna är Pacemaker en distribuerad ändlig tillståndsmaskin som kan samordna start och återhämtning för sammanhängande tjänster på en uppsättning datorer.', 'Pacemaker förstår många olika resurstyper (OCF, SYSV, systemd) och kan korrekt modellera relationerna mellan dem (samplacering och ordningsföljd).', 'Det kan till och med använda teknik som Docker för att automatiskt isolera de resurser som klustret hanterar.', 'Detta paket innehåller regelbiblioteket för Policy Engine.'], 'Tillståndsmaskinen, resurstyperna och regelbiblioteket återges.'), 'libyajl-dev': ('Yet Another JSON Library – utvecklingsfiler', ['Ett litet, snabbt bibliotek för att tolka JavaScript Object Notation (JSON). Det stöder inkrementell tolkning från en ström och överlåter datarepresentationen till kod på högre nivå.', 'Detta paket innehåller headerfilerna och de statiska biblioteken som behövs för att kompilera program som använder yajl-biblioteket.'], 'Inkrementell tolkning och utvecklingsfiler återges.')}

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
