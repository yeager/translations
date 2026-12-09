# LMMS Transifex – rad 1521–1600

Samtliga 80 rader har granskats. 22 korrigeringar sparades med API och verifierades genom återläsning. Ändringarna gäller exportens bitdjup, renderingsstatus, filbläddrartexter, flangeråterkoppling och FreeBoy-svepinställningarnas bitförskjutning.

L10n-lint-parsern uppdaterades så att Qt-platsmarkörer som sitter direkt ihop med ett versaliserat ord (källans `%2Enter`, mål `%2Retur`) känns igen som Qt-format när samma position bevaras. Kontrollen ger därefter 0 fel och 0 varningar; en informationsnotis för källans `time(s)` suffix kvarstår. msgfmt lyckades; svlang hittade inga anglicismer eller skrivregelfel. Hunspell lämnar endast `-inf`, en platsmarkörsammansättning och produktnamnet SlicerT.
