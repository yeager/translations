#!/usr/bin/env python3
"""Stage a source-compared R date-time library description."""
import ddtp_stage_library_source_fixes as staging

staging.FIXES = {
    'r-cran-clock': (
        'Typer och verktyg för datum och tid',
        ['Paketet tillhandahåller ett omfattande bibliotek för hantering av datum och tider med en ny familj av ortogonala datum- och tidstyper. Typerna omfattar varaktigheter, tidpunkter, tider med tidszon och kalendrar. De fördelar ansvaret så att tidszonernas komplexitet bara behöver beaktas när det verkligen behövs. Funktionerna omfattar tolkning och formatering av datum och tider, aritmetik, extrahering och uppdatering av komponenter samt avrundning.'],
        'De fyra typerna, tidszonernas roll och samtliga operationer har kontrollerats.'),
}
if __name__ == '__main__':
    staging.main()
