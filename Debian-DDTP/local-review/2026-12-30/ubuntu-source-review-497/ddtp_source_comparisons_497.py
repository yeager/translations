"""Contextual comparisons against cached Debian descriptions."""
from ddtp_source_comparisons_446 import wrap
P='\n .\n'
REVIEW={
 'libblockdev-lvm3':('LVM-insticksmodul för libblockdev',
 wrap('Insticksmodulen för biblioteket libblockdev, som också är ett fristående bibliotek, tillhandahåller de LVM-relaterade funktionerna.')),
 'libhesiod0':('Projektet Athenas DNS-baserade katalogtjänst – bibliotek',
 wrap('Hesiod är ett bibliotek för namntjänster som kan tillhandahålla allmän namntjänst för en mängd program. Det härstammar från BIND, Berkeley Internet Name Daemon, och utnyttjar nätverkets befintliga DNS-infrastruktur. Det används i flera universitetsnätverk, däribland MIT och Iowa State University.')+P+wrap('Det här paketet innehåller Hesiods delade bibliotek.')),
 'libinvokebinder-java':('Java-DSL för bindning av metodhandtag',
 wrap('Det här Java-biblioteket strävar efter att ge ett mer lättanvänt domänspecifikt språk (DSL) för bindning av metodhandtag.')+P+wrap('Till skillnad från det vanliga MethodHandle-API:t binds handtagen framåt från en käll-MethodType och anpassas till slut till ett slutligt MethodHandle-mål.')+P+wrap('Längs vägen läggs transformationerna på en stack och tillämpas till sist i omvänd ordning, som standard-API:t kräver.')),
 'libjcodings-java':('Java-baserade hjälparklasser för kodningar för Joni och JRuby',
 wrap('Jcodings är ett Java-bibliotek för att hantera JRubys strängkodningar.')),
 'libjitescript-java':('Java-API för att generera JVM-bytekod',
 wrap('jitescript tillhandahåller ett praktiskt domänspecifikt språk runt det populära Java-biblioteket ASM för generering av bytekod. Det är modellerat efter ett Ruby-bibliotek som heter BiteScript med liknande funktioner.')+P+wrap('Målet är att erbjuda ett Java-bibliotek med ett liknande API så att det blir lika smidigt att generera bytekod i Java som BiteScript gör det i JRuby.')),
 'libjruby-joni-java':('Java-portering av reguljäruttrycksbiblioteket Oniguruma',
 wrap('Oniguruma är ett bibliotek för reguljära uttryck. Ett utmärkande drag är att olika teckenkodningar kan anges för varje objekt med ett reguljärt uttryck. De API:er som stöds är GNU regex, POSIX och Onigurumas egna.')),
 'libmousex-nativetraits-perl':('Tillägg till attributgränssnitt för Mouse',
 wrap('Medan Mouse-attribut ger ett sätt att namnge åtkomst-, läs-, skriv- och rensningsmetoder samt predikat tillhandahåller MouseX::NativeTraits vanliga attributmetoder för mer specifika datatyper.')+P+wrap('Som visas i ”SYNOPSIS” anger du datastrukturen via parametern ”traits”. Dessa egenskaper läses in automatiskt, så du behöver inte läsa in MouseX::NativeTraits uttryckligen.')+P+wrap('Tillägget är kompatibelt med Mooses inbyggda egenskaper, även om det inte ingår i kärnan av Mouse.')),
 'libnetty-java':('Ramverk för klient- och serversocklar med Java NIO',
 wrap('Netty är ett Java NIO-ramverk för klienter och servrar som gör det snabbt och enkelt att utveckla nätverksprogram som protokollservrar och klienter. Det förenklar och effektiviserar nätverksprogrammering, exempelvis för TCP- och UDP-socketservrar.')),
}
