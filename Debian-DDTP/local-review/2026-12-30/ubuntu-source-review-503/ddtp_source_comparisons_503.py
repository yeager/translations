"""Contextual comparisons against cached Debian descriptions."""
from ddtp_source_comparisons_446 import wrap, bullets
P='\n .\n'
REVIEW={
 'libhash-diff-perl':('Modul för att skapa skillnaden mellan två hashar',
 wrap('Hash::Diff returnerar skillnaden mellan två hashar som en hash.')),
 'libmoosex-getopt-perl':('Moose-tillägg för att behandla kommandoradsalternativ',
 wrap('MooseX::Getopt är en Moose-roll som tillhandahåller en alternativ konstruktor för att skapa objekt med parametrar som skickats från kommandoraden. Modulen upptäcker automatiskt kommandoradsparametrar genom att undersöka klassens attribut och använder attributets namn som kommandoradsalternativ. Om en typbegränsning har definierats konfigurerar den Getopt::Long så att alternativet hanteras i enlighet med den.')+P+wrap('Som standard betraktas attribut som börjar med understreck som privata och får inget stöd för kommandoradsargument, om inte attributets metaklass sätts till MooseX::Getopt::Meta::Attribute. Du kan också använda detta beteende för att få andra namn och alias för kommandoradsalternativ än standardvärdena.')),
 'libopencsd1':('Bibliotek för avkodning av ARM CoreSight-spårning',
 wrap('Det här biblioteket tillhandahåller ett API som lämpar sig för att avkoda ARM(r) CoreSight(tm)-spårningsströmmar. Det stöder data- och instruktionsspårning med ETMv3, instruktionsspårning med ETMv4, instruktionsspårning med PTM (v1.1), programvaruspårning med STM (v1.1) samt externa eller anpassade avkodare.')+P+wrap('Biblioteket används vanligtvis via perf, men libopencsd-bin innehåller också ett testprogram.')),
 'libpostgresql-jdbc-java':('Java-databasdrivrutin (JDBC) för PostgreSQL',
 wrap('PostgreSQL JDBC Driver låter Java-program ansluta till en PostgreSQL-databas (8.4 eller senare) med standardiserad, databasoberoende Java-kod. Det är en drivrutin med öppen källkod som är skriven helt i Java (typ 4) och kommunicerar med PostgreSQLs inbyggda nätverksprotokoll.')),
 'libre-ocaml-dev':('Bibliotek för reguljära uttryck för OCaml',
 wrap('RE är ett bibliotek för reguljära uttryck för OCaml. Följande typer av reguljära uttryck stöds:')+'\n'+bullets(['Reguljära uttryck i Perl-stil (modulen Re.Perl).','Utökade reguljära uttryck enligt POSIX (modulen Re.Posix).','Reguljära uttryck i Emacs-stil (modulen Re.Emacs).','Filmönster i skalstil (modulen Re.Glob).','Kompatibilitetslager för OCaml:s inbyggda Str-modul (modulen Re.Str).'],'*')+P+wrap('Det går också att bygga reguljära uttryck genom att kombinera enklare reguljära uttryck (modulen Re).')+P+wrap('Det här paketet innehåller utvecklingsmodulerna som behövs för att använda RE i dina program.')),
 'libterm-readpassword-perl':('Be användaren ange ett lösenord',
 wrap('Term::ReadPassword låter dig be användaren ange ett lösenord på traditionellt vis, från tangentbordet utan att det ekas.')+P+wrap('Funktionen read_password frågar efter inmatning, läser en textrad från tangentbordet och returnerar sedan raden till anroparen. Textraden innehåller inte radbrytningstecknet, så du behöver inte använda chomp.')),
 'libvtk9-java':('VTK – stöd för Java',
 wrap('Visualization Toolkit (VTK) är ett objektorienterat högnivåbibliotek som gör det enkelt att skriva C++-program samt Python- och Java-skript för 3D-visualisering.')+P+wrap('Det här paketet tillhandahåller Java-stödet för VTK.')),
 'php-font-lib':('Läs, tolka, exportera och skapa delmängder av olika typsnitt',
 wrap('Ett bibliotek för att läsa, tolka, exportera och skapa delmängder av olika typer av typsnittsfiler.')+P+wrap('Biblioteket kan användas för att:')+'\n'+bullets(['Läsa typsnittsfiler i TrueType-, OpenType- (med TrueType-glyfer) och WOFF-format.','Extrahera grundläggande information (namn, stil med mera).','Extrahera avancerad information (horisontella mått, glyfnamn, glyfformer med mera).','Skapa en Adobe Font Metrics-fil (AFM).'],'*')),
}
