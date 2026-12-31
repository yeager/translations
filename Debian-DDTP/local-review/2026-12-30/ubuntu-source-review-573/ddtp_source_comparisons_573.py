"""Contextual comparisons against cached Debian descriptions."""
from ddtp_source_comparisons_446 import wrap, bullets
P='\n .\n'
REVIEW={
'pacman':('Jaga monster i en labyrint',
 wrap('Du är Pacman och ska äta alla små prickar för att komma till nästa nivå. Du ska också hålla dig undan spökena. Om de tar dig förlorar du ett liv, såvida du inte har ätit en stor prick. Då kan du under en begränsad tid jaga och äta spökena. Det finns också bonusar tillgängliga under en begränsad tid. Ett X ger bara poäng, men en liten Pacman ger ett extra liv.')),
'photocollage':('Grafiskt verktyg för att skapa affischer med fotokollage',
 wrap('PhotoCollage låter dig skapa affischer med fotokollage. Det sammanfogar de inmatade fotografierna till en stor affisch. Bilderna ordnas automatiskt för att fylla hela affischen. Sedan kan du ändra den slutliga layouten, måtten och kanten eller byta plats på bilder i det skapade rutnätet. Den färdiga affischbilden kan sedan sparas i valfri storlek.')),
'php-parser':('Konvertera PHP-kod till ett abstrakt syntaxträd',
 wrap('Syftet med PHP Parser är att förenkla statisk kodanalys och kodbearbetning. Det omvandlar PHP-kod till ett abstrakt syntaxträd och omvänt.')),
'php-psr-event-dispatcher':('Standardgränssnitt för händelsehantering',
 wrap('Det här kodförrådet innehåller gränssnitten som hör till PSR-14.')+P+
 wrap('Observera att detta inte är en egen implementation av en händelsedispatcher. Det är bara gränssnitt som beskriver komponenterna i en sådan. Se specifikationen för mer information.')),
'php-timer':('Verktygsklass för tidtagning',
 wrap('PHP_Timer är en verktygsklass för tidtagning som används av PHPUnit. PHPUnit är en svit för enhetstester i PHP, utformad efter testramverket xUnit.')),
'pmacct':('Trafikbokföring i promiscuous-läge',
 wrap('pmacct är ett verktyg som samlar in trafikinformation (byte och antal paket) genom att lyssna på ett gränssnitt i promiscuous-läge eller efter Netflow-data. Informationen kan användas för debitering, bandbreddshantering, trafikanalys eller grafer över användning.')+P+
 wrap('Data kan lagras i minnet och sedan efterfrågas, visas direkt eller skrivas till en databas. Lagringsmetoderna är mycket flexibla och kan summera totaler eller hålla dem åtskilda.')),
'python3-gpumodules':('Justering och inspektion av AMD-grafikprocessorer',
 wrap('En intern modul som används av Ricks-Labs AMD GPU Utilities.')),
'python3-limits':('Verktyg för hastighetsbegränsning i Python',
 wrap('limits är en Python-modul som tillhandahåller verktyg för att implementera hastighetsbegränsning med olika strategier, exempelvis fasta eller rörliga fönster, och olika lagringsbakändar, exempelvis lagring i minnet, Redis eller memcached.')+P+
 wrap('Det här paketet tillhandahåller Python 3-versionen av modulen limits.')),
'python3-pytest-asyncio':('Stöd för asyncio i pytest',
 wrap('pytest-asyncio är ett bibliotek för att testa asyncio-kod med pytest.')+P+
 wrap('Asyncio-kod skrivs vanligtvis som korutiner, vilket gör den något svårare att testa med vanliga testverktyg. pytest-asyncio tillhandahåller användbara fixturer och markörer för att förenkla testningen.')),
'python3-pyvisa':('Python 3-bindningar för Virtual Instrument Software Architecture',
 wrap('VISA-standarden tillhandahåller ett gemensamt gränssnitt för kommunikation med test- och mätutrustning.')+P+
 wrap('Det här paketet tillhandahåller Python 3-bindningar för VISA.')),
'ripmime':('Extrahera bilagor ur MIME-kodade e-postmeddelanden',
 wrap('ripMIME:s främsta syfte är att extrahera bilagor ur MIME-kodade e-postmeddelanden.')),
'ruby-hike':('Ruby-bibliotek för att hitta filer i en uppsättning sökvägar',
 wrap('Hike är ett Ruby-bibliotek för att hitta filer i en uppsättning sökvägar.')),
}
