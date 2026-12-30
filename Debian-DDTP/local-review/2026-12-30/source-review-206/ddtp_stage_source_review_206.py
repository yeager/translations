#!/usr/bin/env python3
"""Stage directly source-compared Swedish DDTP revisions from checkpoint 206."""
import fcntl, hashlib, json, time
from ddtp_queue_correct_worker import candidate_sha
from ddtp_workbench_semantic_stage import ROOT, draft, stage, append

SOURCE=ROOT/'DDTP-source-review-206.json'
SOURCE_HASH='af111f47375442cb43b9e1a62119f5096af214c2d8a95c04e678e737a931aafe'
# Short text, paragraph translations, and the source comparison.
REVIEW={
 'python3-rcssmin': (
  'CSS-minifierare för Python 3',
  ['Minifieraren bygger på samma regler som YUI-kompressorn, som i sin tur bygger på Isaac Schlueters regellista.',
   'Den här modulen är en ny implementation som prioriterar hastighet framför maximal kompression och därför kan användas vid körning i stället för i ett förbearbetningssteg. RCSSmin utför enbart syntaktisk kompression genom att ta bort blanksteg, kommentarer och eventuellt semikolon. Det utför ingen semantisk kompression, såsom att ta bort tomma block eller slå samman överflödiga egenskaper. Det stöder dock olika CSS-knep genom att låta dem fungera som avsett.',
   'rcssmin.c är en ny implementation av rcssmin.py i C och kan förbättra körtiden med en faktor på omkring 100 beroende på indata. docs/BENCHMARKS i källkodsdistributionen innehåller detaljerna.',
   'Detta paket innehåller Python 3-modulen.'],
  'Syntaktisk och semantisk kompression skiljs åt. Filnamn, regellista och prestandauppgift är bevarade.'),
 'python3-setools': (
  'Python-bindningar för SETools',
  ['SETools är en samling verktyg för att analysera säkerhetspolicyer på SELinux-system.'],
  'SETools, Python-bindningar, säkerhetspolicy och SELinux återges.'),
 'hyfetch': (
  'kommandoradsverktyg för systeminformation',
  ['HyFetch är ett kommandoradsskript som visar information om ditt Linux-system, såsom antalet installerade paket, versionerna av operativsystemet och kärnan, aktivt GTK-tema, CPU-information samt använt och tillgängligt minne. Det är en förgrening av neofetch som lägger till prideflaggans färger på operativsystemets logotyp.',
   'HyFetch kan också integreras med andra verktyg för systeminformation, såsom fastfetch, för att samla in information som sedan visas via hyfetch.'],
  'Systemuppgifterna, förgreningen av neofetch, prideflaggan och fastfetch återges.'),
 'r-cran-bradleyterry2': (
  'Bradley–Terry-modeller',
  ['Specificera och anpassa Bradley–Terry-modellen, inklusive strukturerade versioner där parametrarna relateras till förklarande variabler genom en linjär prediktor och versioner med tävlingsspecifika effekter, såsom hemmafördel.'],
  'Modellanpassning, linjär prediktor och tävlingsspecifika effekter återges.'),
 'r-cran-kableextra': (
  'skapa komplexa tabeller med kable och rörsyntax',
  ['Bygg komplexa HTML- eller LaTeX-tabeller med kable() från knitr och rörsyntaxen från magrittr. Funktionen kable() är en enkel tabellgenerator från knitr. Paketet gör det enklare att bearbeta HTML- eller LaTeX-kod som genereras av kable() och låter användare skapa komplexa tabeller och anpassa stilar med en läsbar syntax.'],
  'Paketnamn, funktion och tabellformat är bevarade.'),
 'r-cran-qap': (
  'heuristik för det kvadratiska tilldelningsproblemet (QAP)',
  ['Implementerar en heuristik med simulerad glödgning för det kvadratiska tilldelningsproblemet (QAP). QAP formulerades ursprungligen som ett lokaliseringsproblem inom operationsanalys och har också tillämpningar inom dataanalys. Problemet är NP-svårt.'],
  'Simulerad glödgning, tillämpningar och NP-svårhet återges.'),
 'magic-wormhole': (
  'säker och enkel dataöverföring mellan datorer',
  ['Magic Wormhole tillhandahåller ett kommandoradsverktyg och ett Python-bibliotek med namnet wormhole som gör det enkelt att överföra korta textstycken eller filer och kataloger av valfri storlek mellan datorer.',
   'De två ändpunkterna identifieras med identiska wormhole-koder. Vanligen genererar och visar den sändande datorn koden, som sedan skrivs in på den mottagande datorn. Koderna är korta och lätta för människor att uttala eftersom ordlistan innehåller fonetiskt åtskilda ord. Mottagarsidan erbjuder tabulatorn för komplettering av kodorden, så oftast behöver bara några tecken skrivas in. Wormhole-koder kan bara användas en gång och behöver inte memoreras.'],
  'Biblioteksnamnet wormhole, ändpunkterna, kodernas engångsanvändning och kompletteringen återges.'),
 'myspell-es': (
  'spansk ordbok för myspell',
  ['Detta är den spanska ordboken för stavningskontrollen myspell, som för närvarande används i OpenOffice.org och Mozillas stavningskontroll. Den bygger på en ispell-ordbok sammanställd av Santiago Rodriguez och Jesus Carretero.'],
  'Språk, stavningskontroller, programnamn och upphovspersoner är bevarade.'),
 'phonon4qt6-backend-vlc': (
  'VLC-bakände för Phonon4Qt6',
  ['Phonon är KF5:s multimedia-API och tillhandahåller ett uppgiftsorienterat abstraktionslager för att fånga, mixa, bearbeta och spela upp ljud- och videoinnehåll.',
   'Detta paket innehåller VLC-bakänden för Phonon4Qt6.'],
  'Phonon, KF5, VLC och samtliga medieuppgifter återges.'),
 'python3-msrest': (
  'körningstid för AutoRest Swagger-klienter i Python 3.x',
  ['Verktyget AutoRest genererar klientbibliotek för åtkomst till REST-baserade webbtjänster. Indata till AutoRest är en specifikation som beskriver REST-API:t i Swagger-format. Detta paket innehåller en Swagger-generator för AutoRest för program i Python 3.x.'],
  'AutoRest, REST, Swagger och Python 3.x återges i respektive sammanhang.'),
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
