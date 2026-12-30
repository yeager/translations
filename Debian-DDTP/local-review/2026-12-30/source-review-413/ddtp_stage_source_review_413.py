#!/usr/bin/env python3
"""Stage direct Swedish source comparisons for snapshot 413."""
import fcntl, json, time
from pathlib import Path
import ddtp_workbench_semantic_stage as s
from ddtp_queue_correct_worker import candidate_sha

REVIEW = {
'libnative-platform-java': ('Java-bindningar för olika plattforms-API:er', ['En samling plattformsoberoende Java-API:er för olika plattformsfunktioner. Stöder OS X, Linux, Solaris och Windows.', 'Dessa API:er stöder Java 5 och senare. Vissa överlappar med API:er som finns i senare Java-versioner.']),
'libnekohtml-java': ('NekoHTML – HTML-tolk för Java', ['NekoHTML är en enkel HTML-skanner och balanserare av taggar som gör det möjligt för programutvecklare att tolka HTML-dokument och komma åt informationen via standardiserade XML-gränssnitt. Tolken kan läsa HTML-filer och rätta många vanliga fel som människor (och datorer) gör när de skriver HTML-dokument. NekoHTML lägger till saknade överordnade element, stänger automatiskt element med valfria sluttaggar och kan hantera felmatchade taggar för element inuti texten.']),
'libpolyglot-maven-java': ('Moduler för Maven i andra JVM-språk', ['Polyglot Maven utnyttjar Mavens kraft genom moderna implementationer av JVM-språket, såsom Groovy, Scala, Clojure och JRuby.']),
'libreflectasm-java': ('Bibliotek för reflektion med kodgenerering', ['ReflectASM är ett mycket litet Java-bibliotek som ger högpresterande reflektion genom kodgenerering. En åtkomstklass genereras för att ställa in och läsa fält, anropa metoder eller skapa en ny instans.', 'Åtkomstklassen använder bytekod i stället för Javas reflektion och är därför mycket snabbare. Den kan också komma åt primitiva fält via bytekod för att undvika boxning.']),
'liburl-encode-perl': ('Modul för kodning och avkodning av application/x-www-form-urlencoded', ['URL::Encode tillhandahåller funktioner för att koda strängar till och avkoda strängar från formatet application/x-www-form-urlencoded.', 'Formatet application/x-www-form-urlencoded kodar en ordnad datamängd av par som består av ett namn och ett värde. Paren avskiljs med et-tecken eller semikolon och namn och värden med likhetstecken. Blanksteg ersätts med plustecken och alla tecken utanför den oavgränsade teckenuppsättningen kodas med procentkodningsschemat som även används för resursidentifierare. En procentkodad oktett skrivs som en teckentriplett bestående av procenttecknet "%" följt av två hexadecimala siffror som anger oktettens numeriska värde.', 'Den oavgränsade teckenuppsättningen omfattar stora och små bokstäver, decimalsiffror, bindestreck, punkt, understreck och tilde.']),
'libreoffice-writer-nogui': ('Kontorspaket – ordbehandlare (variant utan GUI)', ['LibreOffice är ett fullfjädrat kontorspaket som i stort sett kan ersätta Microsoft(R) Office direkt.', 'Detta paket innehåller ordbehandlingskomponenten för LibreOffice.']),
'libsimple-http-java': ('Högpresterande, inbäddningsbar HTTP-motor för Java', ['Målet med Simple är att föra enkelhetens kraft till serversidan av Java. Projektets främsta mål är att tillhandahålla en verkligt inbäddningsbar Java-baserad HTTP-motor som klarar mycket hög belastning.', 'Simple tillhandahåller en helt asynkron tjänstemodell där slutförandet av begäranden drivs av ett internt, transparent övervakningssystem. Detta gör att Simple vida kan överträffa de flesta populära Java-baserade servrar i flerskiktsmiljöer, eftersom det bara kräver ett mycket litet antal trådar för att hantera mycket stora mängder samtidiga klienter.', 'Simple har genomgående överträffat både kommersiella Java Servlet-motorer och sådana med öppen källkod och har ett fullständigt API som är lika användbart för erfarna Java-utvecklare som för nybörjare.']),
'libtemplate-glib-common': ('Mallbibliotek för GLib – gemensamma filer', ['Template-GLib innehåller ett enkelt mallformat med integration med GObject Introspection för egenskaper och metoder. Det skiljer tolkningen av mallar från deras expansion för snabbare expansion. Med det inbäddade uttrycksspråket kan du också definiera räckvidd, egna funktioner och annat.', 'Detta paket innehåller gemensamma datafiler och översättningar.']),
'lingot': ('Noggrann och lättanvänd stämapparat för musikinstrument', ['Lingot är en stämapparat för musikinstrument. Den är noggrann, lättanvänd och mycket konfigurerbar. Den utvecklades ursprungligen för att stämma elgitarrer men kan nu användas för alla instrument.', 'Den ser ut som en analog stämapparat med en mätare som visar den relativa avvikelsen från en viss ton, vilken ton det är och dess frekvens.']),
'libxcb-util-dev': ('Hjälpbibliotek för X C Binding – atom, aux och event', ['Detta paket innehåller header- och biblioteksfilerna som behövs för att bygga program med libxcb-util.', 'Modulen xcb-util tillhandahåller ett antal bibliotek som bygger på libxcb, kärnbiblioteket för X-protokollet, och några av tilläggsbiblioteken. Dessa experimentella bibliotek tillhandahåller hjälpfunktioner och gränssnitt som gör det rena X-protokollet mer användbart. Några av biblioteken tillhandahåller också klientkod som inte strikt ingår i X-protokollet men som traditionellt har tillhandahållits av Xlib.']),
'libxtables-dev': ('Netfilter xtables-bibliotek – utvecklingsfiler', ['Ramverket iptables/xtables har ersatts av nftables. Du bör överväga att migrera nu.', 'Detta paket innehåller utvecklingsfilerna för libxtables.']),
'libzip-ocaml': ('OCaml-komprimeringsbibliotek (körningsbibliotek)', ['Detta bibliotek för Objective Caml ger enkel åtkomst till komprimerade filer i ZIP- och GZIP-format samt till Java JAR-filer. Det tillhandahåller funktioner för att läsa och skriva sådana komprimerade filer.', 'Detta paket innehåller endast de delade stödbiblioteken för körning.']),
}

def main():
 with (s.ROOT/'.ddtp-workbench-stage.lock').open('a') as lock:
  fcntl.flock(lock,fcntl.LOCK_EX)
  existing={r['package'] for r in json.loads(s.EVIDENCE.read_text())}
  jobs=[]
  for raw in json.loads(Path('DDTP-source-review-413.json').read_text()):
   name=raw['package']
   if name not in REVIEW or name in existing: continue
   short,paras=REVIEW[name]
   row=s.draft(dict(raw,status='language_review',local_short=short,local_paragraphs=paras))
   if not row:
    print(name,'held by draft checks',flush=True)
    continue
   entry=dict(package=name,source_sha256=row['source_sha256'],candidate_sha256=candidate_sha(row),item=row,status='compared',protocol='local-assistant-source-v1',manual_note='Assistant source comparison of Swedish prose and technical identifiers.',compared_at=time.time(),timestamp=time.time())
   jobs.append((row,entry))
  if jobs:
   s.stage(jobs)
   for _,entry in jobs:s.append(entry)
  print('Source-compared candidates processed',len(jobs),flush=True)

if __name__=='__main__':main()
