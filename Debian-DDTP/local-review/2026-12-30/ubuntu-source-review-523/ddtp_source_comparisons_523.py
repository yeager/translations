"""Contextual comparisons against cached Debian descriptions."""
from ddtp_source_comparisons_446 import wrap
P='\n .\n'
REVIEW={
'python3-pylsqpack':('Python-omslag för QPACK-biblioteket ls-qpack',
 wrap('Ett omslag för biblioteket ls-qpack. Det tillhandahåller Python-objekten Decoder och Encoder för att läsa och skriva HTTP/3-huvuden som komprimerats med QPACK.')),
'ruby-faraday':('Klientbibliotek för HTTP/REST-API:er',
 wrap('Faraday är ett HTTP-klientbibliotek som tillhandahåller ett gemensamt gränssnitt för många adaptrar, såsom Net::HTTP, och använder sig av Rack-mellanprogram vid bearbetning av cykeln för begäran och svar.')),
'ruby-rchardet':('Automatisk identifiering av teckenkodning för Ruby',
 wrap('CharDet är ett bibliotek som automatiskt identifierar teckenkodning ”lika smart som din webbläsare”.')),
'ruby-roadie-rails':('Bibliotek för att skapa HTML-e-post i Rails-program',
 wrap("Det här paketet integrerar biblioteket 'roadie' från paketet ruby-roadie med Rails-program.")+P+wrap('Det kan användas i läget ”Automatic”, där nästan allt hanteras automatiskt, eller i läget ”Manual”, där programutvecklare kan finjustera detaljer efter sina specifika behov.')),
'ruby-sync':('Tvåfaslås med räknare',
 wrap('Det här paketet tillhandahåller gem-paketet sync, som i huvudsak är en modul som tillhandahåller ett tvåfaslås med en räknare.')+P+wrap('Det ingick i Rubys kärna men separerades i Ruby 2.7')),
'ruby-websocket-extensions':('Generisk hanterare för tillägg till WebSocket-anslutningar',
 wrap('Ett minimalt ramverk som stöder implementation av WebSocket-tillägg frikopplade från huvudprotokollet. Bibliotekets mål är att ett WebSocket-tillägg ska kunna skrivas och användas med vilket protokollbibliotek som helst genom att definiera abstrakta representationer av ramar och meddelanden som låter moduler samarbeta.')),
'ruby-zeitwerk':('Effektiv och trådsäker automatisk inläsare av konstanter',
 wrap('Zeitwerk implementerar automatisk inläsning av konstanter med Rubys semantik. Varje gem-paket och program kan ha en egen oberoende inläsare med egen konfiguration, inflektor och loggare. Det stöder automatisk inläsning, förinläsning, omläsning och omedelbar inläsning.')),
'sccache':('Kompilatorcache för snabb omkompilering av C/C++/Rust-kod',
 wrap('Sccache är en kompilatorcache. Den snabbar upp omkompilering genom att lagra tidigare kompileringar i en cache och upptäcka när samma kompilering görs igen.')+P+wrap('Jämfört med ccache lagrar sccache inte bara C- och C++-kod utan även Rust-kod och kan lagra sin cache med vissa molnlagringstjänster, men spårar objekt med deras fullständiga sökvägar (ccache spårar objekt mer flexibelt).')),
}
