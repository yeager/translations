#!/usr/bin/env python3
"""Stage direct source comparisons for desktop and data descriptions."""
import ddtp_stage_library_source_fixes as staging

staging.FIXES = {
    'tuxtype-data': (
        'Datafiler för det pedagogiska skrivträningsspelet med Tux',
        ['Paketet innehåller grafik, ljud, teman och ordlistor för tuxtype.',
         'TuxTyping är ett pedagogiskt spel för att lära sig skriva på tangentbordet med Tux, Linuxpingvinen.'],
        'Typing avser tangentbordsträning. Filtyperna och Tux har kontrollerats.'),
    'xfce4-power-manager-data': (
        'Strömhanterare för Xfce – arkitekturoberoende filer',
        ['Strömhanteraren för Xfce-skrivbordet låter bärbara användare ställa in en energiprofil för två lägen, ”batteridrift” och ”nätdrift”. Användare av stationära datorer kan åtminstone ändra DPMS-inställningarna och CPU-frekvensen i inställningsdialogen.',
         'Paketet innehåller arkitekturoberoende filer.'],
        'Batteri- och nätdrift samt inställningarna för stationära datorer har kontrollerats.'),
    'liborcus-parser-0.21-0': (
        'Bibliotek för bearbetning av kalkylbladsdokument – parserbibliotek',
        ['Orcus är ett bibliotek som tillhandahåller en samling fristående filter för filbearbetning. Det är för närvarande inriktat på filter för kalkylbladsdokument, men filter för andra typer av kontorsprogram, exempelvis ordbehandling och presentationer, övervägs.',
         'Biblioteket innehåller för närvarande filter för xlsx, ods, csv och allmänna XML-format.',
         'Paketet innehåller parserbiblioteket.'],
        'Befintliga format och de filter som övervägs har kontrollerats.'),
    'libedataserverui4-1.0-0t64': (
        'GTK4-verktygsbibliotek för Evolution Data Server',
        ['Dataservern, som heter Evolution Data Server, ansvarar för att hantera kalender- och adressboksinformation.',
         'Paketet är ett verktygsbibliotek för GTK4-gränssnitt till evolution-data-server.'],
        'Produktnamnet och förhållandet till GTK4 har kontrollerats.'),
    'libopengl-dev': (
        'Leverantörsneutralt GL-dispatchbibliotek – OpenGL-utvecklingsfiler',
        ['Detta är en implementation av det leverantörsneutrala dispatchskiktet som fördelar OpenGL API-anrop mellan flera leverantörer per skärm.',
         'Paketet tillhandahåller utvecklingsmiljön för att kompilera program mot OpenGL-biblioteket.'],
        'Fördelningen av API-anrop per skärm och utvecklingsmiljön har kontrollerats.'),
}
if __name__ == '__main__':
    staging.main()
