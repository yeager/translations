"""Contextual comparisons against cached Debian descriptions."""
from ddtp_source_comparisons_446 import wrap, bullets
P='\n .\n'
REVIEW={
 'libfungw1':('Fungws kärnbibliotek med API',
 wrap('Fungw är ett litet, portabelt bibliotek skrivet i C (C89) som hanterar dynamiska funktionsanrop mellan olika programmeringsspråk.')+P+wrap('Det här paketet installerar fungws kärnbibliotek som tillhandahåller API:t, men innehåller inga bindningar till skriptspråk.')),
 'libimap-admin-perl':('Perl-modul för administration av IMAP-servrar',
 wrap('IMAP::Admin tillhandahåller grundläggande funktioner för administration av IMAP-servrar, bland annat för att skapa och ta bort brevlådor samt ställa in uppgifter som kvoter och åtkomsträttigheter. Den bör teoretiskt fungera med alla RFC-kompatibla IMAP-servrar och gör även CAPABILITY-kontroller för att avgöra om specifika tillägg stöds.')),
 'libpod-spell-perl':('Formaterare för enkel stavningskontroll av POD',
 wrap('Pod::Spell är en POD-formaterare vars utdata lämpar sig för att kontrollera dokumentets stavning. Pod::Spell liknar Pod::Text men lägger inte stor vikt vid själva formateringen och utelämnar sådant som liknar Perl-symboler eller Perl-jargong. På så sätt slipper stavningskontrollen klaga på okända ord som ”`$thing\'” eller ”`Foo::Bar\'” eller ”hashref”.')),
 'libtest-warn-perl':('Testmodul för att kontrollera vilka varningar som genereras',
 wrap('Test::Warn ger ett enkelt sätt att testa vilka varningar som utlöses i Perl-kod. Den är kompatibel med verktygsfamiljen Test::More och liknar Test::Exception.')),
 'nbdkit':('Verktygslåda för att skapa NBD-servrar',
 wrap('NBD är ett protokoll för åtkomst till blockenheter (hårddiskar och liknande) över ett nätverk. nbdkit är en flertrådad NBD-server med ett väldokumenterat, enkelt insticks-API och en garanti om stabilt ABI som gör det enkelt att skapa ”okonventionella” blockenheter.')+P+wrap('Det här paketet tillhandahåller programmet nbdkit och insticksmodulerna file, gzip och xz.')),
 'qgit':('Qt-program för att visa GIT-träd',
 wrap('Med qgit kan du bläddra i revisionsträdet, visa patchinnehåll och ändrade filer samt grafiskt följa olika utvecklingsgrenar. Huvudfunktionerna är:')+'\n'+bullets([
 'Visa revisioner, diffar, filhistorik, filannoteringar och arkivträd.',
 'Checka in ändringar visuellt genom att välja ut ändrade filer.',
 'Tillämpa eller formatera patchserier från valda incheckningar och dra och släppa incheckningar mellan två instanser av qgit.',
 'qgit implementerar ett grafiskt gränssnitt (GUI) för de vanligaste StGIT-kommandona, som push/pop och apply/format för patchar. Du kan också skapa nya patchar eller uppdatera den översta befintliga med samma semantik som git commit, det vill säga välja ut enskilda ändrade filer.'],'*')),
 'sqlite3-tools':('Kommandoradsgränssnitt för SQLite 3 (verktyg)',
 wrap('Det här paketet innehåller olika verktyg som:')+'\n'+bullets(['showdb','showjournal','showstat4','showwal','sqldiff','sqlite3_analyzer'])),
}
