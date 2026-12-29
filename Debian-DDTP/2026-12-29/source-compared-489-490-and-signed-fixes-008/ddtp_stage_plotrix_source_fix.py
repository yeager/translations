#!/usr/bin/env python3
"""Stage plotrix with function identifiers preserved from the source."""
import ddtp_stage_library_source_fixes as staging

staging.FIXES = {
    'r-cran-plotrix': (
        'GNU R-paket med olika ritfunktioner',
        ['Detta R-paket tillhandahåller många diagram och olika funktioner för etiketter samt skalning av axlar och färger. Några av dem är',
         'arctext: Visa text längs en cirkelbåge. barhier: Visa hierarkiskt sammanhörande variabler. barp: Rita stapeldiagram. bin.wind.records: Klassificera vindriktnings- och vindhastighetsposter. centipede.plot: Rita ett centipeddiagram. clock24.plot: Rita värden på en urtavla med 24 timmar. color.legend: Visa en förklaring som kopplar kategorier eller värden till färger. dotplot.mtb: Rita punktdiagram i Minitab-stil. gantt.chart: Rita ett Gantt-schema. intersectDiagram: Visa snitt mellan mängder. multhist: Rita flera histogram som stapeldiagram. polar.plot: Rita värden på ett cirkulärt rutnät från 0 till 360 grader. vectorField: Visa vektorer med storlek och riktning. weighted.hist: Rita ett viktat histogram.',
         'Med mera. Läs mer om paketet på http://cran.r-project.org/web/packages/plotrix/plotrix.pdf'],
        'Samtliga funktionsnamn, beskrivningar och länken har jämförts med källan.'),
}

if __name__ == '__main__':
    staging.main()
