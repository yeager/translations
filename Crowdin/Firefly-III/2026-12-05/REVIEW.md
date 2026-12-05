# Firefly III — svensk Crowdin-granskning

Datum: 2026-12-05 · Projekt 143875 · språk `sv-SE`.

## Utfört

- Hämtade fullständiga engelska källfiler och svenska projektfiler lokalt.
- Radgranskade nya strängar i budget-, webhook-, prenumerations-, transaktions-, konto- och rapportgränssnittet mot källtext och sammanhang.
- Skickade och verifierade **107 nya översättningsförslag** under den fortsatta granskningen; 8 strängar QA-rättades genom att ersätta egna tidigare förslag.
- Använde lokal svensk TM och FOSS-terminologin för uttryck som *prenumeration*, *transaktion*, *webhook*, *reguljärt uttryck* och *växelkurs*.
- Körde Crowdin QA, `l10n-lint` och `hunspell -d sv_SE` på granskningsbatcherna. Hunspell-markerade produktnamn, kod/URL-delar och vissa tekniska sammansättningar; dessa bedömdes i sitt sammanhang.

## Aktuell status

- 4 033 källsträngar; exporten har 2 679 översatta och 1 354 `needs-translation`; inga tomma mål.
- `l10n-lint`: 0 fel, 740 varningar. Flertalet gäller fortfarande strängar som inte översatts.
- Crowdin QA efter rättningarna har kvar dublettnotiser och enstaka stavningsnotiser för teknikord, men inga tal-, platshållar-, skiljeteckens- eller symbolfel i de korrigerade batcherna.
- Förslagen är inskickade men kan behöva godkännas av projektets korrekturläsare.

## Arkiv

`source/` och `swedish/` innehåller lokala projektfiler. XLIFF före/efter, batchförslag, API-verifiering, QA, lint och nedladdningsmanifest finns i samma katalog.
