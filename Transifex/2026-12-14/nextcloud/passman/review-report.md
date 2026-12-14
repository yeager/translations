# Nextcloud Passman – radgranskning

## Underlag och tidigare täckning

- Transifex-projekt: `o:nextcloud:p:nextcloud`; resurs: `o:nextcloud:p:nextcloud:r:passman`.
- Releasevillkoret är uppfyllt: Passman 2.6.3, uppdaterad 2026-09-22 enligt [Nextcloud App Store](https://apps.nextcloud.com/apps/passman/releases?platform=9).
- Färsk API-inventering: 382 stabila käll-/översättnings-ID:n, alla med svensk måltext.
- Lokal historik och Nextcloud-TMX kontrollerades. Inga tidigare granskade ID:n för resursen `passman` hittades. Två Passman WebExtension-rader och nio Android-rader finns sedan tidigare, men de hör till andra resurser och räknas inte som täckning här.

## Batch 1

- 40/382 rader individuellt granskade mot källtext, occurrences, PHP-kommentarer och Passman-kontext.
- 11 måltexter korrigerade och samtliga 40 rader API-readback-verifierade.
- `msgfmt --check --check-format`, `l10n-lint`, svlang `check`, `svengelska`, `skrivregler`, Hunspell-sv och platshållarkontroll körda. 0 linterfel/varningar, 0 svlang-träffar och 0 platshållaravvikelser.
- 40 granskade former tillagda i Nextcloud-TMX. Transifex-kontot kan inte sätta `reviewed`-flaggan.
- Kvar i resursen: 342 rader. Fortsätt från rad 41.
