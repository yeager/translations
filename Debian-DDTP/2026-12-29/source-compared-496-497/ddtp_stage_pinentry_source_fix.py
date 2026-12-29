#!/usr/bin/env python3
"""Stage a source-compared description of the terminal input dialog."""
import ddtp_stage_library_source_fixes as staging

staging.FIXES = {
    'pinentry-tty': (
        'Enkel terminalinmatning av PIN-kod eller lösenordsfras för GnuPG',
        ['Paketet innehåller ett program för säker inmatning av PIN-koder eller lösenordsfraser. Det försöker se till att den inmatade informationen varken växlas ut till disk eller lagras tillfälligt någonstans. Funktionen är särskilt användbar när man anger lösenordsfraser i krypteringsprogram som GnuPG eller i e-postklienter som använder det. Programmet använder ett öppet protokoll och är därför inte knutet till någon särskild programvara.',
         'Programmet i paketet visar en fråga efter PIN-koden och kommunicerar direkt med den styrande terminalen. Det har få beroenden och är därför användbart för användare med enkla terminaler eller liknande begränsade miljöer. Andra paket erbjuder smidigare textdialoger med curses på mer kapabla terminaler eller PIN-dialoger med ett X-verktygsbibliotek.'],
        'Terminaltyperna, curses, X och GnuPG har jämförts med källan.'),
}

if __name__ == '__main__':
    staging.main()
