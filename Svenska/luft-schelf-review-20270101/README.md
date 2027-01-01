# Luft – Schelf, svensk granskning

88 poster i Babblebirds granskningskö radgranskades mot aktuell engelsk text. Äldre tillägg som saknades i källan togs bort där de ändrade innebörden. Fluent-referenser, pluralformer och attributet .needs bevarades.

Ändringarna sparades i Babblebirds gränssnitt. Vid återläsning via publikt API matchade samtliga 88 måltexter, källorna var oförändrade och alla hade status translated utan stale. Detta styrker sparandet i tjänsten. Införande i huvudgrenen och formellt godkännande är inte verifierade.

changes.json innehåller före- och eftertexter med källor. verification.json innehåller återläsningen. build.py bygger granskningskopian från translations.txt och review-inventory.json. verify.py jämför med tjänsten.

## Kontroller

Fluent-parsern godkände 88 käll- och målpar. L10n-lint gav 0 fel och 0 varningar. Msgfmt, svlang, hunspell-sv, Swedish FOSS Terminology och svenska översättningsminnen kördes. Resultat finns i katalogen. Term- och minnesträffar är förslag och kan avvika i sammanhanget. Kontrollerna ersätter inte semantisk granskning.
