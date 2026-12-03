# Hunspell-SV-undantag — gnome-desktop/master/desktop-gpl

Kontrollen kördes med `hunspell -d sv_SE` efter att XML-taggar och adressmarkeringar tagits bort. Följande nio flaggade ord är korrekta och lämnas därför kvar:

- `Free`, `Foundation`, `Inc`, `License`: delar av egennamnet Free Software Foundation eller licensnamnet GNU General Public License.
- `Fifth`, `Floor`, `MA`: oförändrade delar av Free Software Foundations postadress.
- `Pawlo`: efternamn i befintliga översättarkrediter.
- `objektkod`: korrekt svensk teknisk sammansättning för *object code*.

En separat körning på den sammanfogade texten flaggade även `at`, men ordet finns inte i den kontrollerade översättningstexten. Det återkom inte när översättningstexten delades upp i ord före Hunspell-kontrollen och räknas inte som stavningsfel.
