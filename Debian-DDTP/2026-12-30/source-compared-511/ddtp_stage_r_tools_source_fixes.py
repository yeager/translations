#!/usr/bin/env python3
"""Stage source-compared R and Jupyter descriptions."""
import ddtp_stage_library_source_fixes as staging

staging.FIXES = {
    'r-cran-deriv': (
        'GNU R-paket för symbolisk derivering',
        ['En R-baserad lösning för symbolisk derivering. Den stöder både användardefinierade funktioner och substitution av funktioner i argumenten till funktioner som ska deriveras. Viss symbolisk förenkling ingår.'],
        'Symbolisk derivering, användardefinierade funktioner och substitution har kontrollerats.'),
    'r-cran-fastmatch': (
        'GNU R-paket för snabbare matchning vid upprepade uppslag',
        ['Detta R-paket tillhandahåller en snabb ersättning för matchningsfunktionen i fall som kräver upprepade uppslag. Efter det första uppslaget är det mycket snabbt eftersom hashtabellen behålls i minnet.'],
        'Matchning, upprepade uppslag och hashtabellen har kontrollerats.'),
    'python3-jupyter-events': (
        'Händelsesystem för Jupyter-program och tillägg',
        ['Jupyter Events är ett konfigurerbart händelsesystem som låter Jupyters Python-program, till exempel Jupyter Server, JupyterLab Server och JupyterHub, sända händelsestrukturerade data som beskriver vad som händer i programmet. Annan programvara, till exempel klientprogram som JupyterLab, kan lyssna efter och reagera på händelserna.',
         'Paketet installerar biblioteket för Python 3.'],
        'Jupyter-programmens namn och skillnaden mellan händelseproducenter och klienter har kontrollerats.'),
}
if __name__ == '__main__':
    staging.main()
