"""Contextual source comparisons using exact paragraph hints."""
from ddtp_source_comparisons_446 import wrap, paras, bullets
N=chr(10)
P=N+' .'+N
REVIEW={
 'fonts-yrsa-rasa': ('Teckensnitt med öppen källkod för latin och gujarati',
  wrap('Det här paketet tillhandahåller fria teckensnitt för gujaratisk skrift, som främst används i den indiska delstaten Gujarat.')+
  P+wrap('Följande teckensnitt ingår:')+N+bullets(['Yrsa (latin)','Rasa (gujarati)'],'*')),
 'libayatana-appindicator3-dev': ('Ayatana-applikationsindikatorer (utvecklingsfiler, GTK-3+)',
  wrap('Ett bibliotek och en indikator för att hämta menyer från program och placera dem i panelen.')+
  P+wrap('Det här paketet innehåller filer som behövs för att bygga program (GTK-3+).')),
 'libtcl9.0': ('Tcl (Tool Command Language) v9.0 – biblioteksfiler för körning',
  wrap('Tcl är ett kraftfullt, lättanvänt, plattformsoberoende tolkat skriptspråk som kan bäddas in i andra program. Det här paketet innehåller Tcl-biblioteket och stödkod för att köra Tcl-kompatibla program. Den här versionen har trådstöd.')),
 'libibnetdisc5t64': ('Diagnostikbibliotek för InfiniBand',
  wrap('InfiniBand är en switchad kommunikationslänk som används inom högpresterande databehandling och i företags datacenter. Dess egenskaper omfattar hög genomströmning, låg latens, tjänstekvalitet och reservväxling. Det är utformat för att vara skalbart.')+
  P+wrap('Det här paketet tillhandahåller bibliotek som krävs för InfiniBand-diagnostikprogrammen.')),
 'libsigrokcxx4t64': ('Hårdvarudrivrutinsbibliotek för sigrok – delat bibliotek',
  wrap('Libsigrok är ett delat bibliotek som tillhandahåller grundläggande drivrutiner för åtkomst till logikanalysatorer samt stöd för filformat för in- och utmatning.')+
  P+wrap('Det här paketet innehåller det delade C++-biblioteket.')),
}
