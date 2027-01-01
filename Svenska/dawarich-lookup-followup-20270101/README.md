# Dawarich – kontroll av direkta översättningsuppslag

I [PR 4212](https://github.com/Freika/dawarich/pull/4212) har länken i tomt samlarläge ändrats till den befintliga nyckeln places.index.places. Tidigare användes en saknad nyckel med engelsk reservtext, vilket gav ”Places” även på svenska. Commit 72200b08f955fcd8f7864b86adde2328b53b9fd0.

Med Ruby 3.3.8 och I18n 1.15.2 verifierades Places och Platser. Av 1 337 direkta, bokstavliga punktseparerade referenser fanns 1 331 i den engelska projektkatalogen, och samtliga dessa fanns även på svenska. Sex datum- och talnycklar finns utanför projektets egna kataloger. Dynamiska nycklar och relativa uppslag ingår inte i denna kontroll.

Msgfmt, l10n-lint, svlang, hunspell-sv, svensk FOSS-terminologi och svenska översättningsminnen kördes för den berörda texten. Full Rails- och webbläsarkörning gjordes inte.
