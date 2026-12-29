#!/usr/bin/env python3
"""Stage source-compared statistics and monitoring descriptions."""
import ddtp_stage_library_source_fixes as staging

staging.FIXES = {
    'r-cran-catools': (
        'Verktyg för glidande fönster, GIF, Base64, ROC AUC med mera',
        ['Paketet innehåller flera grundläggande hjälpfunktioner, bland annat funktioner för statistik i glidande fönster, läsning och skrivning av binära GIF- och ENVI-filer, snabb beräkning av AUC, LogitBoost-klassificering, kodning och avkodning av base64 samt summa och kumulativ summa (cumsum) utan avrundningsfel.'],
        'Statistikfunktionerna, filformaten och funktionerna för summor har jämförts med källan.'),
    'ganglia-monitor': (
        'Verktyg för klusterövervakning – noddemon',
        ['Ganglia är en skalbar miljö för klusterövervakning i realtid som samlar in klusterstatistik i ett öppet och väldefinierat XML-format.',
         'Paketet innehåller kärnprogrammet för övervakning.'],
        'Övervakning av kluster och kärnprogrammets funktion har kontrollerats.'),
}

if __name__ == '__main__':
    staging.main()
