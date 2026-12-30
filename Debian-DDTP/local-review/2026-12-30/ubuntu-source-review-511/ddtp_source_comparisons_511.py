"""Contextual comparisons against cached Debian descriptions."""
from ddtp_source_comparisons_446 import wrap, bullets
P='\n .\n'
REVIEW={
 'fonts-b612':('Läsligt typsnitt för skärmar i flygplanscockpitar',
 wrap('År 2010 inledde Airbus ett forskningssamarbete med ENAC och Université de Toulouse III om en framåtblickande studie för att definiera och validera ett flygtypsnitt. Utmaningen var att förbättra visningen av information på cockpitens skärmar, särskilt läsligheten och läskomforten, samt att optimera cockpitens övergripande enhetlighet.')+P+wrap('Två år senare vände sig Airbus till Intactile DESIGN för att utforma typsnittets åtta typografiska varianter. Det fick namnet B612 med hänvisning till flygaren Saint-Exupérys fiktiva asteroid och fick fullständig konturjustering för alla tecken.')+P+wrap('Huvudegenskaperna är:')+'\n'+bullets(['Maximera avståndet mellan tecknens former','Respektera de olika bokstävernas grundformer','Harmonisera formerna och deras mellanrum'] ,'-')),
 'go-mtpfs':('Montera MTP-enheter via FUSE',
 wrap('Go-mtpfs är ett enkelt FUSE-filsystem för att montera Android-enheter som MTP-enheter.')+P+wrap('Det visar alla lagringsområden på enheten i monteringen och läser bara filmetadata när det behövs, vilket gör monteringen snabb. Det använder Android-tillägg för att läsa och skriva delar av data, så hantering av stora filer kräver inget extra utrymme i /tmp.')),
 'libcxl1':('Verktygsbibliotek för hantering av Compute Express Link-enheter',
 wrap('CXL (Compute Express Link) är en familj av PCIe-baserade protokoll som kan användas för att ansluta snabba I/O- och minnesenheter. Det här biblioteket innehåller kod för att räkna upp, fråga efter information om och konfigurera sådana enheter.')),
 'libkseexprui4':('Inbäddningsbar motor för uttrycksutvärdering – delat UI-bibliotek',
 wrap('SeExpr är ett inbäddningsbart språk för aritmetiska uttryck som ger flexibel konstnärlig kontroll och anpassning vid skapande av datorgrafik. Exempel på användning är procedurell geometrisyntes, bildsyntes, simuleringsstyrning, folkanimering och geometrisk deformering.')+P+wrap('KSeExpr är en avknoppning av SeExpr som främst används för Krita.')+P+wrap('Det här paketet innehåller det delade UI-biblioteket.')),
 'libmongoc2-2':('MongoDB:s C-klientbibliotek – körtidsfiler',
 wrap('libmongoc är det officiellt stödda MongoDB-klientbiblioteket för C-program.')+P+wrap('Det här paketet innehåller körtidsbiblioteken för libmongoc, för program som har byggts med libmongoc.')),
 'libmoosex-types-datetime-perl':('Moose-tillägg för DateTime-relaterade typbegränsningar och typomvandlingar',
 wrap('MooseX::Types::DateTime samlar flera Moose::Util::TypeConstraints med typomvandlingar, utformade för att fungera med uppsättningen objekt i DateTime.')),
 'libpxp-ocaml-dev':('OCaml-bibliotek som implementerar en validerande XML-1.0-tolk',
 wrap('PXP är en validerande tolk för XML-1.0 som skrivits helt i Objective Caml.')+P+wrap('PXP är det nya namnet på tolken som tidigare kallades ”Markup”. PXP betyder ”Polymorphic XML parser” och betonar dess mest användbara egenskap, att API:t är polymorft och kan konfigureras så att olika objekt används för att lagra olika typer av element.')),
 'librpc-xml-perl':('Perl-implementation av XML-RPC-protokollet',
 wrap('RPC::XML är en Perl-modul som implementerar XML-RPC-protokollet. Den tillhandahåller klasser för exempelklienter och -servrar, en server utformad som Apache location-handler samt en uppsättning klasser för databearbetning som används av dem.')),
}
