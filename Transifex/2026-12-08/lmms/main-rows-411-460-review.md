# LMMS — radgranskning 411–460 (2026-12-09)

- Hämtade hela svenska resursen från Transifex: 3 048 källsträngar och 3 048 översättningar; inga rader saknades.
- Granskade samtliga 50 rader 411–460 mot engelsk källa, svensk måltext och UI-kontext.
- Förbättrade 26 måltexter i intervallet och 10 upprepade strängar i andra sammanhang. 36 värden ska läsas tillbaka från API efter uppladdning.
- Granskningsfilen omfattar de 50 raderna och 10 upprepade strängarna. Ändringskopian lagrar hela katalogsnapshoten med 3 048 rader.

## Kontroller

- l10n-lint: 60 granskade poster, 0 fel och 0 varningar.
- svlang natural: 36 ändrade måltexter; minsta och genomsnittliga betyg 10/10; inga varningar.
- svlang skrivregler: 0 fynd.
- svlang-anglicismkontrollen flaggade LFO-amplitud, SO1 och SO2. De är dokumenterade LFO-/utgångsidentifierare i ljudkontext, inte oavsiktliga engelska ord.
- Hunspell svenska flaggade endast LFO-amplitud, SO1 och SO2; dessa kontrollerades manuellt som tekniska termer/identifierare.
- Platshållarkontroll: 0 avvikelser.
- Termkontroll: `Frekvenssvep`, `Skiftregisterbredd`, `högerskiftning` och `Ljudprogram` jämfördes med den lokala svenska FOSS-termbanken. `Pulskvot` kontrollerades mot svensk elektroteknisk terminologi.

## Källor och termbeslut

LMMS-manualen beskriver FreeBoy som en Game Boy-ljudkrets och definierar sweep step length, sweep right-shift amount, wave pattern duty, channel volume och shift register width. För duty cycle används den svenska tekniska termen **pulskvot**. LMMS dokumenterar att Flanger-parametern **Amount** styr LFO-amplituden. SoundFont-manualen beskriver **Bank** som bank med patchar och **Patch** som valt ljud/instrument; därför används **Ljudprogram**, vilket också är den befintliga LMMS-termen i PatchesDialog.

- FreeBoy: https://lmms.io/pdf/lmms-manual-0.4.12.pdf#page=122
- SoundFont Player: https://lmms.io/pdf/lmms-manual-0.4.12.pdf#page=124
- Flanger: https://docs.lmms.io/user-manual/effects/flanger
- Pulskvot: https://www.fluke.com/sv-se/las-mer/blogg/elektriska/vad-ar-pulskvot
- Lokal termdata: `Flatpak-L10n/KiCad/2026-12-06/swedish-foss-termbank.tsv`

## Radbeslut

| Rad | Källtext | Före | Efter | Beslut |
|---:|---|---|---|---|
| 411 | Low-shelf active | Låghylla aktiv | Lågfrekvent hyllfilter aktiverat | Ändrad |
| 412 | Peak 1 active | Topp 1 aktiv | Toppfilter 1 aktiverat | Ändrad |
| 413 | Peak 2 active | Topp 2 aktiv | Toppfilter 2 aktiverat | Ändrad |
| 414 | Peak 3 active | Topp 3 aktiv | Toppfilter 3 aktiverat | Ändrad |
| 415 | Peak 4 active | Topp 4 aktiv | Toppfilter 4 aktiverat | Ändrad |
| 416 | High-shelf active | Höghylla aktiv | Högfrekvent hyllfilter aktiverat | Ändrad |
| 417 | LP active | LP aktiv | Lågpassfilter aktiverat | Ändrad |
| 418 | LP 12 | LP 12 | LP 12 | Behållen |
| 419 | LP 24 | LP 24 | LP 24 | Behållen |
| 420 | LP 48 | LP 48 | LP 48 | Behållen |
| 421 | HP 12 | HP 12 | HP 12 | Behållen |
| 422 | HP 24 | HP 24 | HP 24 | Behållen |
| 423 | HP 48 | HP 48 | HP 48 | Behållen |
| 424 | Low-pass type | Lågpasstyp | Typ av lågpassfilter | Ändrad |
| 425 | High-pass type | Högpasstyp | Typ av högpassfilter | Ändrad |
| 426 | Analyse IN | Analysera IN | Analysera in | Ändrad |
| 427 | Analyse OUT | Analysera UT | Analysera ut | Ändrad |
| 428 | Delay samples | Fördröjning i sampel | Fördröjning i sampel | Behållen |
| 429 | LFO frequency | LFO-frekvens | LFO-frekvens | Behållen |
| 430 | Amount | Mängd | LFO-amplitud | Ändrad |
| 431 | Stereo phase | Stereofas | Stereofas | Behållen |
| 432 | Feedback | Återkoppling | Återkoppling | Behållen |
| 433 | Noise | Brus | Brus | Behållen |
| 434 | Invert | Invertera | Invertera | Behållen |
| 435 | Sweep time | Sveptid | Tid för frekvenssvep | Ändrad |
| 436 | Sweep direction | Svepriktning | Frekvenssvepets riktning | Ändrad |
| 437 | Sweep rate shift amount | Svephastighets skiftmängd | Storlek på högerskiftningen i frekvenssvepet | Ändrad |
| 438 | Wave pattern duty cycle | Vågmönster arbetscykel | Vågmönstrets pulskvot | Ändrad |
| 439 | Channel 1 volume | Kanal 1 volym | Volym för kanal 1 | Ändrad |
| 440 | Volume sweep direction | Volym svepriktning | Volymsvepets riktning | Ändrad |
| 441 | Length of each step in sweep | Längd för varje steg i svep | Längd på varje steg i frekvenssvepet | Ändrad |
| 442 | Channel 2 volume | Kanal 2 volym | Volym för kanal 2 | Ändrad |
| 443 | Channel 3 volume | Kanal 3 volym | Volym för kanal 3 | Ändrad |
| 444 | Channel 4 volume | Kanal 4 volym | Volym för kanal 4 | Ändrad |
| 445 | Shift Register width | Skiftregisterbredd | Skiftregisterbredd | Behållen |
| 446 | Right output level | Höger utmatningsnivå | Höger utgångsnivå | Ändrad |
| 447 | Left output level | Vänster utgångsnivå | Vänster utgångsnivå | Behållen |
| 448 | Channel 1 to SO2 (Left) | Kanal 1 till SO2 (vänster) | Kanal 1 till SO2 (vänster) | Behållen |
| 449 | Channel 2 to SO2 (Left) | Kanal 2 till SO2 (vänster) | Kanal 2 till SO2 (vänster) | Behållen |
| 450 | Channel 3 to SO2 (Left) | Kanal 3 till SO2 (vänster) | Kanal 3 till SO2 (vänster) | Behållen |
| 451 | Channel 4 to SO2 (Left) | Kanal 4 till SO2 (Vänster) | Kanal 4 till SO2 (vänster) | Ändrad |
| 452 | Channel 1 to SO1 (Right) | Kanal 1 till SO1 (Höger) | Kanal 1 till SO1 (höger) | Ändrad |
| 453 | Channel 2 to SO1 (Right) | Kanal 2 till SO1 (höger) | Kanal 2 till SO1 (höger) | Behållen |
| 454 | Channel 3 to SO1 (Right) | Kanal 3 till SO1 (höger) | Kanal 3 till SO1 (höger) | Behållen |
| 455 | Channel 4 to SO1 (Right) | Kanal 4 till SO1 (höger) | Kanal 4 till SO1 (höger) | Behållen |
| 456 | Treble | Diskant | Diskant | Behållen |
| 457 | Bass | Bas | Bas | Behållen |
| 458 | Bank | Bank | Bank | Behållen |
| 459 | Patch | Inställning | Ljudprogram | Ändrad |
| 460 | Gain | Förstärkning | Förstärkning | Behållen |
| 815 | Channel 1 volume | Kanal 1 volym | Volym för kanal 1 | Ändrad |
| 848 | Patch | Inställning | Ljudprogram | Ändrad |
| 958 | Patch | Inställning | Ljudprogram | Ändrad |
| 1590 | Sweep time | Sveptid | Tid för frekvenssvep | Ändrad |
| 1592 | Sweep rate shift amount | Svephastighets skiftmängd | Storlek på högerskiftningen i frekvenssvepet | Ändrad |
| 1594 | Wave pattern duty cycle | Vågmönster arbetscykel | Vågmönstrets pulskvot | Ändrad |
| 1598 | Length of each step in sweep | Längd för varje steg i svep | Längd på varje steg i frekvenssvepet | Ändrad |
| 1613 | Sweep direction | Svepriktning | Frekvenssvepets riktning | Ändrad |
| 1614 | Volume sweep direction | Volym svepriktning | Volymsvepets riktning | Ändrad |
| 2301 | Patch | Inställning | Ljudprogram | Ändrad |

## Upprepade strängar i andra sammanhang

De här raderna uppdateras samtidigt så samma begrepp får samma svenska term: 815, 848, 958, 1590, 1592, 1594, 1598, 1613, 1614, 2301.

## Uppladdning och återläsning

36 ändrade svenska måltexter skickades till Transifex API i två PATCH-anrop. En ny full hämtning av resursen (3 048 översättningar) bekräftade exakt överensstämmelse för samtliga 36 ändringar. Försök att sätta granskningsstatus (`reviewed=true`) avslogs med HTTP 403: kontot saknar rättighet att granska resursöversättningar. Översättningarna är uppladdade men har därför inte markerats som granskade i Transifex. API-svar och återläsning finns i samma katalog.
