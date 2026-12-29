#!/usr/bin/env python3
"""Stage source-compared Perl and multimedia descriptions."""
import ddtp_stage_library_source_fixes as staging

staging.FIXES = {
    'liblog-message-simple-perl': (
        'Förenklat gränssnitt till Log::Message',
        ['Log::Message::Simple tillhandahåller standardiserade funktioner för loggning med hjälp av modulen Log::Message.'],
        'Båda modulnamnen och loggningsfunktionen har kontrollerats.'),
    'libtext-diff-perl': (
        'Perl-modul för att hitta skillnader i filer och postuppsättningar',
        ['Text::Diff tillhandahåller grundläggande funktioner som liknar GNU-verktyget diff. Det har långt färre funktioner än GNU diff men är bättre integrerat med Perl och tillgängligt på alla plattformar. För små filer är det ofta snabbare än att anropa systemets körbara diff-program och för större filer i regel långsammare. Även om det inte garanteras ge samma utdata som systemets diff-kommando är utdata ofta identiska.'],
        'Jämförelsen med GNU diff, filstorlekarna och förbehållet om utdata har kontrollerats.'),
    'phonon4qt5-backend-vlc': (
        'VLC-bakände för Phonon4Qt5',
        ['Phonon är KF5:s multimedia-API som tillhandahåller ett uppgiftsorienterat abstraktionslager för att fånga, mixa, bearbeta och spela upp ljud- och videoinnehåll.',
         'Paketet innehåller VLC-bakänden för Phonon4Qt5.'],
        'Phonon, KF5, VLC och samtliga ljud- och videouppgifter har kontrollerats.'),
}
if __name__ == '__main__':
    staging.main()
