#!/usr/bin/env python3
"""Stage directly source-compared Swedish DDTP revisions from checkpoint 360."""
import fcntl, hashlib, json, time
from ddtp_queue_correct_worker import candidate_sha
from ddtp_workbench_semantic_stage import ROOT, draft, stage, append

SOURCE=ROOT/'DDTP-source-review-360.json'
SOURCE_HASH='25f3117e4603422a8d93973528ad7924c7b10083eb5abd9aecbd740f08cb5d90'
REVIEW={'dhcpdump': ('Tolka DHCP-paket från ett nätverksgränssnitt', ['Detta paket tillhandahåller ett verktyg för att visualisera DHCP-paket på ett nätverksgränssnitt för att analysera DHCP-klienters begäranden och serversvar.', 'Version 2.00 lägger till ett interaktivt textgränssnitt (TUI) som visar paket grupperade efter session.'], 'Compared DHCP requests, responses and sessions.'), 'thunderbird-l10n-cs': ('Tjeckiskt språkpaket för Thunderbird', ['Thunderbird är en e-postklient som lämpar sig för fri distribution. Målet med Thunderbird är att skapa ett fristående e-postprogram för flera plattformar med gränssnittsspråket XUL.', 'Detta paket innehåller översättningen av Thunderbird till tjeckiska.'], 'Compared language and XUL.'), 'fonts-culmus-fancy': ('Dekorativa hebreiska typsnitt', ['Flera dekorativa hebreiska typsnitt ingår, Anka, ComixNo2, Dorian, Farissol, Gan, Gladia, Hillel, Horev, Journal, Ktav Yad, Lulav, Ozrad och Trashim.', 'Dessa tillkommer utöver grunduppsättningen i baspaketet Culmus.', 'Varianter i TrueType- och OpenType-format ingår.'], 'Compared font names and formats.'), 'glimpse': ('Sök snabbt igenom hela filsystem', ['Glimpse, som står för GLobal IMPlicit SEarch, är ett populärt indexerings- och söksystem för UNIX som låter dig söka igenom en stor mängd filer mycket snabbt. Glimpse stöder de flesta av agreps alternativ (agrep är vår kraftfullare version av grep), däribland ungefärlig matchning (t.ex. för att hitta felstavade ord), booleska sökningar och även vissa begränsade former av reguljära uttryck.'], 'Compared indexing and query features.'), 'gssproxy': ('Bakgrundstjänst för privilegieseparation för GSSAPI', ['Program kan välja att använda GSS-Proxy för hantering av GSSAPI-autentiseringsuppgifter, vilket innebär att de inte får direkt åtkomst till själva uppgifterna. GSSAPI-operationer överlåts också till gssproxy-tjänsten, vilket gör den lämplig även för anrop från kärnan.', 'Detta paket innehåller både själva gssproxy-tjänsten och GSSAPI-mellanskiktet för befintliga program.'], 'Compared credential separation and interposer.'), 'elpa-emacsql': ('SQL-databasgränssnitt på hög nivå för Emacs (abstraktioner)', ['EmacSQL är ett Emacs Lisp-gränssnitt på hög nivå för SQLite (främst), PostgreSQL, MySQL och potentiellt andra SQL-databaser.', 'Detta paket innehåller abstraktionerna på hög nivå och alla bakändar, däribland SQLite, PostgreSQL och MySQL.'], 'Compared databases and abstractions.'), 'jc': ('Verktyg för JSON-utdata från kommandoradsverktyg', ['jc omvandlar utdata från många kommandoradsverktyg och filtyper till JSON för enklare tolkning i skript. Detta möjliggör fortsatt kommandoradsbearbetning av utdata genom att koppla samman kommandon med rör.'], 'Compared JSON conversion and pipes.'), 'libalien-wxwidgets-perl': ('Perl-modul för att hitta wxWidgets-binärfiler', ['Alien::WxWidgets är en enkel Perl-modul som identifierar konfigurationsinställningar för ett installerat wxWidgets. Den är användbar vid byggande av moduler som kräver wxWidgets och tillhandahåller nödvändig kompileringsinformation som relevanta länkar- och kompilatorflaggor.'], 'Compared wxWidgets build metadata.'), 'kiriki': ('Tärningsspelet Yahtzee', ['Kiriki är ett tärningsspel för upp till sex spelare, där varje spelare kastar fem tärningar för att få kombinationer med högsta poäng.', 'Detta paket ingår i KDE:s spelmodul.'], 'Compared player and dice counts.'), 'libghc-hashable-dev': ('Klass för typer som kan omvandlas till ett hashvärde', ['Det definierar en klass, Hashable, för typer som kan omvandlas till ett hashvärde. Klassen finns för att stödja hashbaserade datastrukturer. Paketet tillhandahåller instanser för grundläggande typer och ett sätt att kombinera hashvärden.', 'Detta paket tillhandahåller ett bibliotek för programspråket Haskell. Se http://www.haskell.org/ för mer information om Haskell.'], 'Compared Hashable and Haskell link.'), 'libghc-transformers-compat-dev': ('Litet kompatibilitetslager för äldre versioner av transformers', ['Detta paket innehåller bakåtporterade versioner av typer som lades till i transformers 0.3 och 0.4 för användare som behöver kompatibilitet med transformers 0.2 eller 0.3 för att köra på äldre versioner av plattformen, men också behöver dessa typer.', 'Detta paket tillhandahåller ett bibliotek för programspråket Haskell. Se http://www.haskell.org/ för mer information om Haskell.'], 'Compared compatibility versions and link.'), 'libqmobipocket6-3': ('Qt6-bibliotek för att läsa Mobipocket-dokument', ['QMobipocket6 är ett Qt6-bibliotek för att läsa Mobipocket-dokument.', 'Detta paket ingår i KDE:s grafikmodul.'], 'Compared Qt version and module.'), 'libreoffice-l10n-sr': ('Kontorspaket – språkpaket för serbiska', ['LibreOffice är ett fullfjädrat kontorspaket som nästan direkt kan ersätta Microsoft(R) Office.', 'Detta paket innehåller lokaliseringen av LibreOffice till serbiska. Det innehåller användargränssnittet, mallarna och funktionerna för autotext. (Observera att allt detta inte finns för alla språk). Du kan byta språk för användargränssnittet med hjälp av locales-systemet.', 'Stavningsordböcker, avstavningsmönster, synonymordböcker och hjälp ingår inte i detta paket. Vissa finns i separata paket (myspell-*, hyphen-*, mythes-*, libreoffice-help-*).', 'Om du bara vill kunna kontrollera stavningen med mera på andra språk kan du installera extra ordböcker, avstavningsmönster och synonymordböcker oberoende av språkpaketen.'], 'Compared Serbian and separate language resources.')}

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
