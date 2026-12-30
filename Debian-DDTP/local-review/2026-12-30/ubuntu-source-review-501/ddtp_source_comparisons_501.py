"""Contextual comparisons against cached Debian descriptions."""
from ddtp_source_comparisons_446 import wrap
P='\n .\n'
REVIEW={
 'python3-wtforms':('Flexibelt bibliotek för validering och rendering av formulär för Python 3',
 wrap('WTForms är ett flexibelt bibliotek för validering och rendering av formulär vid webbutveckling i Python. Det fungerar med valfritt webbramverk och valfri mallmotor. Det stöder datavalidering, CSRF-skydd, internationalisering (I18N) med mera. Det finns flera bibliotek från gemenskapen som ger närmare integrering med populära ramverk.')+P+wrap('Det här paketet innehåller modulen för Python 3.')),
 'ruby-net-http-digest-auth':('Implementation av Digest Access Authentication enligt RFC 2617',
 wrap('Fristående Ruby-bibliotek som implementerar Digest Access Authentication. Det här paketet är helt oberoende av Net::HTTP och integreras inte fullständigt med det.')),
 'verilator':('Snabb och fri Verilog-simulator',
 wrap('Verilator är den snabbaste fria Verilog HDL-simulatorn och slår många kommersiella simulatorer. Den kompilerar syntetiserbar Verilog (inte testbänkskod!), samt vissa PSL-, SystemVerilog- och syntespåståenden, till C++- eller SystemC-kod. Den är utformad för stora projekt där snabb simulering är av största vikt och lämpar sig särskilt väl för att generera körbara processormodeller åt team som utformar inbyggd programvara.')),
 'vmpk':('Virtuellt MIDI-pianotangentbord',
 wrap('Virtual MIDI Piano Keyboard genererar och tar emot MIDI-händelser. Det producerar inget ljud självt men kan styra en MIDI-synt (antingen maskinvara eller programvara, intern eller extern). Du kan spela MIDI-toner med både datorns tangentbord och musen. Du kan använda det virtuella pianotangentbordet för att visa MIDI-toner som spelas från ett annat instrument eller en MIDI-filspelare.')),
 'codespell':('Hitta och rätta vanliga stavfel i textfiler',
 wrap('codespell är utformat för att hitta och rätta vanliga stavfel i textfiler. Det är främst avsett för att kontrollera felstavade ord i källkod men kan även användas för andra filer.')),
 'eartag':('Redigera taggar i ljudfiler',
 wrap('Ear Tag är en enkel redigerare för taggar i ljudfiler. Den är främst avsedd för snabba ändringar eller massredigering av spår i album eller EP-skivor. Till skillnad från andra taggredigerare kräver Ear Tag inte att användaren ställer in en musikbiblioteksmapp.')+P+wrap('Ear Tag stöder både dator- och mobilformat.')+P+wrap('Ear Tag är ett GNOME Circle-program.')),
 'elpa-emacsql-sqlite':('SQL-databasgränssnitt på hög nivå för Emacs (attrapp för SQLite-bakände)',
 wrap('Det här paketet var SQLite-bakänden men är nu ett attrapppaket och kan tas bort utan problem.')),
 'elpa-tuareg':('Emacs-läge för OCaml-program',
 wrap('OCaml (Objective Caml) är ett programmeringsspråk med funktionell programmering, föränderliga datastrukturer, algebraiska datatyper och typinferens.')+P+wrap('Det här paketet tillhandahåller tuareg-mode för att redigera OCaml-program med Emacs och XEmacs. Det fungerar även med Caml Light, föregångaren till OCaml.')+P+wrap('Tuareg hanterar automatiskt indrag i Objective Caml- och Caml-Light-kod. Viktiga delar av koden markeras med Font-Lock. Det ger stöd för att köra en interaktiv OCaml-toplevel och en felsökare.')+P+wrap('Ett annat populärt Emacs-läge för att redigera OCaml-filer är caml-mode, som finns i paketet elpa-caml. Tuareg försöker ge bättre resultat än caml-mode. Reglerna för indrag skiljer sig något men ligger närmare indragen i klassiska funktionella språk. Tuareg ger åtkomst till vissa funktioner i caml-mode.')),
}
