"""Contextual comparisons against cached Debian descriptions."""
from ddtp_source_comparisons_446 import wrap, bullets
P='\n .\n'
REVIEW={
'cdemu-daemon':('Huvuddemon för CDEmu',
 wrap('Det här är CDEmu-demonen, demondelen av CDEmu-paketet, en fri CD/DVD-ROM-enhetsemulator under GPL för Linux.')+P+
 wrap('Den tar emot SCSI-kommandon från kärnmodulen och bearbetar dem och skickar tillbaka begärda data till kärnan. Demonen implementerar själva den virtuella enheten, med en instans per enhet som registrerats av kärnmodulen. Den använder libMirage, ett bibliotek för åtkomst till avbildningar som ingår i CDEmu, för åtkomst till avbildningar, exempelvis sektoravläsning.')+P+
 wrap('Demonen registrerar sig på D-BUS system- eller sessionsbuss beroende på vilka alternativ som anges och exponerar där ett gränssnitt som klienter kan använda för att styra den.')),
'elpa-avy':('Hoppa till objekt i Emacs med trädmetoden',
 wrap("Det här paketet tillhandahåller en generell kompletteringsmetod som bygger på ett balanserat beslutsträd där varje kandidat är ett löv. För att gå från roten till ett önskat löv kan man vanligtvis använda en följd av 'read-key'.")+P+
 wrap("För att 'read-key' ska vara meningsfullt behöver trädet visas på ett lämpligt sätt med ett tecken vid varje förgreningsnod. Metoden fungerar därför bara för sådant som du kan se på skärmen på en gång:")+P+
 bullets(['Teckenpositioner','Positioner där ord eller delar av ord börjar','Positioner där rader börjar','Länkpositioner','Fönsterpositioner'],'*')+P+
 wrap("Om du känner till det populära paketet 'ace-jump-mode' gör det här paketet allt det gör och mer, utan besväret med implementationen.")),
'leafnode':('NNTP-server för små webbplatser',
 wrap("Leafnode är en nyhetsserver som passar små webbplatser med begränsad bandbredd och bara några få användare ('leaf'-platser). Den håller reda på vilka grupper som läses och hämtar bara artiklar i dessa grupper. Leafnode har utformats för att inte kräva underhåll och för att vara enkelt att installera.")+P+
 wrap('Perl krävs för att använda vissa valfria funktioner i paketet för att hantera diskussionsgrupper med mycket låg trafik.')),
'libcatch2-dev':('Automatiserade testfall för C++ i headerfiler',
 wrap('Catch2 är främst ett ramverk för enhetstestning i C++, men det tillhandahåller också grundläggande funktioner för mikrobenchmarking och enkla BDD-makron.')+P+
 wrap('Catch2:s främsta fördel är att det är både enkelt och naturligt att använda. Testnamn behöver inte vara giltiga identifierare, påståenden liknar vanliga booleska C++-uttryck och avsnitt ger ett smidigt lokalt sätt att dela kod för uppsättning och nedmontering i tester.')+P+
 wrap('Om du har använt Catch2 v2, se filen migrate-v2-to-v3.md i paketets dokumentation. Version 3 medför flera betydande ändringar, där den största är att Catch2 inte längre är ett bibliotek med en enda headerfil. Catch2 fungerar nu som ett vanligt bibliotek med flera headerfiler och separat kompilerad implementation.')),
'libconfig-file-ocaml-dev':('OCaml-bibliotek för konfigurationsfiler (utvecklingsfiler)',
 wrap('Config_file är ett OCaml-bibliotek för att hantera ett programs konfigurationsfiler. Du definierar helt enkelt dina alternativ så sköter biblioteket inläsning och sparande av dem. Varje alternativ definieras från en alternativklass, exempelvis ett ”int”-alternativ, eller från en kombination av klasser, exempelvis för att skapa alternativ av typen ”list of int”.')),
'libdata-messagepack-stream-perl':('Strömmande deserialiserare för MessagePack',
 wrap('Data::MessagePack::Stream är ett alternativ till Data::MessagePack::Unpacker. Till skillnad från den ursprungliga uppackaren stöder den här modulen en intern buffert och kan hantera strömmande data korrekt.')),
'libfile-sync-perl':('Perl-gränssnitt till sync() och fsync()',
 wrap('File::Sync tillhandahåller Perl-gränssnitt till Unix-systemanropet sync(2) och POSIX.1b-anropet fsync(2). Anropet fsync() behövs för att lägga meddelanden i qmail-maildir-kataloger, och sync() ingår för fullständighetens skull.')),
'libkadm5srv8t64-heimdal':('Bibliotek för Heimdal Kerberos',
 wrap('Heimdal är en fri implementation av Kerberos 5 med målet att vara kompatibel med MIT Kerberos.')+P+
 wrap('Det här paketet innehåller serverbiblioteket för kadmin.')),
}
