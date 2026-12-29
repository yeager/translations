#!/usr/bin/env python3
"""Stage source-compared library and documentation descriptions."""
import ddtp_stage_library_source_fixes as staging

staging.FIXES = {
    'libplumb2t64': (
        'Återanvändbara klusterbibliotek – libplumb2t64',
        ['Paketet innehåller biblioteket plumber från cluster-glue, paketet med återanvändbara klusterkomponenter.',
         'Installera detta paket om du vill använda klusterhanteraren pacemaker.'],
        'Biblioteks- och paketnamnen plumber, cluster-glue och pacemaker har bevarats.'),
    'libplumbgpl2t64': (
        'Återanvändbara klusterbibliotek – libplumbgpl2t64',
        ['Paketet innehåller GPL-versionen av biblioteket plumber från cluster-glue, paketet med återanvändbara klusterkomponenter.',
         'Installera detta paket om du vill använda klusterhanteraren pacemaker.'],
        'GPL-versionen och namnen plumber, cluster-glue och pacemaker har kontrollerats.'),
    'libpod-latex-perl': (
        'Modul för att konvertera Pod-data till formaterad LaTeX',
        ['Pod::LaTeX är en modul för att konvertera dokumentation i Pod-format till LaTeX. Kommandot pod2latex använder modulen för konverteringen.',
         'Pod::LaTeX är en klass som ärver från Pod::Select.'],
        'Perl-klassernas fullständiga namn och kommandot pod2latex har bevarats.'),
    'sarg': (
        'Rapportgenerator för Squid-analyser',
        ['Sarg är en rapportgenerator för Squid som visar vilka webbplatser användarna besöker på internet. Sarg skapar rapporter i HTML med uppgifter om bland annat användare, IP-adresser, byte, webbplatser och tider.'],
        'Squid och Sarg har bevarats som namn. Rapportfälten har jämförts med källan.'),
}

if __name__ == '__main__':
    staging.main()
