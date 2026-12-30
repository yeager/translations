"""Contextual comparisons against cached Debian descriptions."""
from ddtp_source_comparisons_446 import wrap, bullets
P='\n .\n'
REVIEW={
 'ruby-xml-simple':('Enkelt Ruby-API för att läsa och skriva XML',
 wrap('Klassen XmlSimple erbjuder ett enkelt API för att läsa och skriva XML. Det är en Ruby-översättning av Grant McLeans Perl-modul XML::Simple. Enkelt uttryckt konverterar den automatiskt XML-dokument till en Ruby-hash.')),
 'sdcc-libraries':('Small Device C Compiler (bibliotek)',
 wrap('SDCC är en C-kompilator för mikrokontrollerfamiljerna Intel MCS51, HC08, PIC, GameBoy Z80, DS80S390, Z80, Z180 och STM8.')+P+wrap('Det här paketet innehåller kärnbiblioteket för SDCC.')),
 'xfce-polkit':('Resurssnål PolicyKit-autentiseringsagent för Xfce',
 wrap('En autentiseringsagent för PolicyKit som integreras med skrivbordsmiljön Xfce.')+P+wrap('Den samverkar med PolicyKit-demonen för att ge utökade privilegier till grafiska program (GUI-program) som behöver dem.')),
 'xvkbd':('Virtuellt tangentbord i programvara för X11',
 wrap('xvkbd är ett virtuellt (grafiskt) tangentbordsprogram för X Window System som gör det möjligt att mata in tecken i andra klientprogram genom att klicka på ett tangentbord som visas på skärmen. Det kan användas i system utan maskinvarutangentbord, exempelvis kioskterminaler eller handhållna enheter. Programmet kan också skicka tecken som anges som kommandoradsalternativ till en annan klient.')),
 'dablin':('DAB- och DAB+-mottagarklient för CLI och GTK+ GUI',
 wrap('Det här programmet spelar upp en DAB- eller DAB+-ljudtjänst, antingen från en mottagen direktsändning eller från en lagrad ensembleinspelning (ramjusterad ETI-NI). DABlin stöder både DAB-tjänster (MP2) och DAB+-tjänster (AAC-LC, HE-AAC, HE-AAC v2).')),
 'gummi':('Enkel LaTeX-redigerare med förhandsvisning i realtid',
 wrap('Gummi är en LaTeX-redigerare baserad på GTK3. Grundfunktionerna är:')+'\n'+bullets(['Panel för förhandsvisning av det kompilerade dokumentet i realtid,','BibTeX-integrering,','Hjälpmedel för tabeller och matriser,','Export till PDF,','Felkontroll,','Syntaxmarkering,','Stavningskontroll,','Dokumentstatistik,','Beständig konfiguration.'])),
 'ibus-pinyin':('Pinyin-motor för IBus',
 wrap('ibus-pinyin är en IBus-baserad inmatningsmotor för kinesiska.')+P+wrap('Mer information om inmatningsmetoden pinyin finns på http://en.wikipedia.org/wiki/Pinyin_method')+P+wrap('Det här paketet innehåller inmatningsmetoden pinyin.')+P+wrap('Den här inmatningsmetoden för pinyin är föråldrad. Nya användare bör byta till ibus-libpinyin, som är en modern implementation av inmatningsmetoden pinyin.')),
 'libepub0':('Bibliotek för EPUB-filformatet – körtidsbibliotek',
 wrap('ebook-tools tillhandahåller sätt att komma åt och konvertera olika filformat för e-böcker.')+P+wrap('Det här C-biblioteket är fritt och portabelt. Det innehåller metoder för att tolka EPUB-filer och extrahera deras innehåll. ')+P+wrap('Det här paketet tillhandahåller det huvudsakliga epub-biblioteket.')),
}
