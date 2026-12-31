"""Contextual comparisons against cached Debian descriptions."""
from ddtp_source_comparisons_446 import wrap, bullets
P='\n .\n'
REVIEW={
'libbidi-clojure':('Dubbelriktad URI-dirigering för Clojure',
 wrap('Dubbelriktad URI-dirigering. Som compojure, men när du vill gå åt båda hållen. Om du tillhandahåller REST-resurser bör du ge länkar till andra resurser. Utan fullt stöd för att skapa URI:er från hanterare blir koden kopplad till dirigeringen. Kort sagt kommer hårdkodade URI:er förr eller senare att sluta fungera.')+P+
 wrap('bidi tillhandahåller ett sätt att skapa URI:er från hanterare.')),
'libbio-db-ncbihelper-perl':('Samling hjälprutiner för frågor till NCBI-databaser',
 wrap('Tillhandahåller en gemensam plats för att konfigurera några vanliga metoder för frågor till NCBI:s webbdatabaser. Bio::DB::NCBIHelper centraliserar bara metoderna för att skapa en URL för frågor till NCBI GenBank och NCBI GenPept samt den gemensamma borttagningen av HTML i postprocess_data().')+P+
 wrap('Bas-URL:en för NCBI-frågor är:')+'\n https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi'),
'libblockdev-btrfs3':('BTRFS-insticksmodul för libblockdev',
 wrap('Insticksmodulen för biblioteket libblockdev, som samtidigt är ett fristående bibliotek, tillhandahåller BTRFS-relaterad funktionalitet.')),
'libcdi0':('Biblioteket Climate Data Interface (cdi)',
 wrap('CDI är ett gränssnitt i C och Fortran för åtkomst till klimatmodelldata. Dataformaten GRIB, netCDF, SERVICE, EXTRA och IEG stöds.')),
'libcheshire-clojure':('Snabb JSON-kodning för Clojure',
 wrap('Cheshire är ett snabbt bibliotek för JSON-kodning i Clojure baserat på clj-json och clojure-json, med ytterligare funktioner som kodning av Date/UUID/Set/Symbol och stöd för SMILE. Det erbjuder hastigheten hos clj-json och funktionerna hos clojure-json.')),
'libclj-digest-clojure':('Bibliotek för meddelandesammandrag för Clojure',
 wrap('clj-digest tillhandahåller implementationer för meddelandesammandrag i Clojure och hanterar följande typer:')+'\n'+
 bullets(['java.lang.String','Byte-array','java.io.File','java.io.InputStream','Sekvenser av byte-arrayer'],'*')+P+
 wrap('Det stöder alla algoritmer för meddelandesammandrag som tillhandahålls av Java.')),
'libclj-time-clojure':('Datum- och tidsbibliotek för Clojure',
 wrap('clj-time är ett datum- och tidsbibliotek för Clojure som omsluter Java-biblioteket Joda Time.')),
'libcomidi-clojure':('HTTP-ruttdefinitioner för Clojure',
 wrap('Comidi är ett bibliotek med hjälpfunktioner och omslag med syntaktiskt socker liknande compojure kring webbroutningsbiblioteket bidi. Det syftar till att låta dig definiera webbrutter som utnyttjar styrkorna hos både bidi och compojure:')+P+
 bullets(['Ruttdefinitioner är enkla datastrukturer som kan kombineras och inspekteras.','Hjälpfunktioner och makron för att definiera rutter ger fortfarande den behändiga syntaxen från compojure.'],'*')),
'libcompojure-clojure':('Koncist routningsbibliotek för Ring',
 wrap('Compojure är ett litet routningsbibliotek för Ring som låter webbprogram byggas av små, fristående delar.')),
'libconvert-pem-perl':('Perl-modul för att läsa och skriva krypterade ASN.1 PEM-filer',
 wrap('Convert::PEM läser och skriver krypterade ASN.1 PEM-filer. Filerna kan krypteras med en symmetrisk chiffersalgoritm, exempelvis 3DES.')),
'libcore-async-clojure':('Asynkron programmering med kanaler för Clojure',
 wrap('core.async är ett Clojure-bibliotek som utformats för att tillhandahålla funktioner för asynkron programmering och kommunikation.')),
'libcpath-clojure':('Samla filer på klassökvägen transparent',
 wrap('cpath-clj är ett litet bibliotek för att transparent samla filer på klassökvägen utifrån en angiven baskatalog. Eftersom katalogen kan finnas inuti en JAR-fil är det inte alltid enkelt att göra detta.')),
}
