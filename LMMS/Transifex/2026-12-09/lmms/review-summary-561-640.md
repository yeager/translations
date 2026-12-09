# LMMS Transifex review, rows 561–640

Manually reviewed all 80 strings in resource `o:lmms:p:lmms:r:lmms`. Seven existing translations were corrected and saved through the Transifex API; all seven were read back and matched exactly. The API account can edit translations but cannot mark them reviewed/proofread.

Corrections: Release Mid → Återhämtningstid för mellanregistret; Range → Maximal dämpning; Lookahead → Förhandsgranskning av ljudet; Lookahead Length → Fördröjningstid; VCF Envelope Mod/Decay → VCF-envelopmodulering / VCF-envelopavklingning; Oscillator speed → Oscillatorfrekvens.

Mallets-instrument terms Pressure, Motion and Speed were checked against STK's BandedWG controls and Swedish violin terminology: Stråktryck, Stråkrörelse, Stråkhastighet. Those existing translations were already correct.

QA: `msgfmt --check` passed; `l10n-lint` reported no errors (length warnings on descriptive UI labels); svlang checks and Hunspell ran. Exact-match TM and glossary were checked; no conflicting exact TM match was found for the revised contexts.
