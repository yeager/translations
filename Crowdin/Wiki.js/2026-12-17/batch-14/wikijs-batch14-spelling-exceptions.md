# Stavningsundantag — Wiki.js batch 14

Crowdins QA hittade sju möjliga stavfel. De har granskats mot svensk användning, källkod och sammanhang; samtliga är korrekta facktermer eller sammansättningar.

| Form | Skäl |
|---|---|
| `RFC-text` | Korrekt sammansättning med den tekniska förkortningen RFC. |
| `sidgraf`, `sidgrafen` | Svensk sammansättning för grafen över wikisidorna; kort och tydlig UI-term. |
| `hash` | Etablerad kryptografisk term i lösenordsstyrkeberäkningen; avser en långsam lösenordshash. |
| `lösenfras`, `lösenfraser` | Svensk term för passphrase som består av flera ord. |
| `API-nycklar` | Korrekt svensk sammansättning med förkortningen API. |
| `32`, `256` och `0–9`, `a–z`, `A–Z` | Tekniska längd- och teckenområden som ska bevaras exakt. |

`l10n-lint` har inga fel eller varningar. Dess enda informationsnotis gäller att `{time}` har flyttats från början av meningen för naturlig svensk ordföljd.
