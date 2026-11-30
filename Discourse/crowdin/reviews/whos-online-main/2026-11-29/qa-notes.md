# QA-anteckningar: Who’s Online

- `msgfmt --check --check-format` och `l10n-lint --language sv --terminology --reference source.pot` passerade.
- Formatkontroller bekräftade att `%{count}` bara finns i pluralformen `other` för sträng 91978, att båda pluralformerna i 59281/59285 är kompletta och att inga tre identiska bokstäver förekommer i följd.
- Hunspell flaggar endast den tekniska platshållaren `count` i `%{count}` och varumärket `Discourse`.
- `svlang` ger V2-flaggor för korrekta fragment i hjälprader och korrekta imperativ. De lästes manuellt; inga språkfel hittades.
- Crowdin kandidat-QA flaggar enbart varumärket `Discourse` i kategorinamnet. Branch-status visar 15/16 QA-kontroller passerade, 1 misslyckades. QA-felet är förenligt med den dokumenterade varumärkesflaggan; Crowdin visar ingen strängdiagnos via progress-API:t.
- `Discourse` behålls som varumärke först i kategorinamnet enligt strängkontexten. Funktionsnamnet översätts till den korta nominalfrasen `Användare på nätet`; översättningen använder användarens termval `insticksmodul`.
