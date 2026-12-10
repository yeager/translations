# Hardmode Expansion Swedish localization — batch 19

Reviewed and filled 25 previously empty geographic-name strings (appearances 1140–1343) in Transifex. Preserved place names where Swedish has no established translated form, restored diacritics (Asunción, São Paulo, Lübeck), and used established Swedish exonyms (Archangelsk, Novorossijsk). API target state was preflighted per entry; all 25 submissions were separately read back and matched.

QA: PO compiled with `msgfmt`; `l10n-lint --language sv --terminology` reported no issues; `svlang svengelska` and `svlang skrivregler --enable-interpunktion` reported no findings. Hunspell `sv_SE` output contains proper names and place-name compounds for manual acknowledgement.

The full live resource snapshot after this batch contains 1,685 strings: 1,381 filled and 304 empty. Locale: `sv`.
