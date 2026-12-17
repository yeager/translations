# Stavningsundantag för GitLab

Hunspell kördes med den svenska `sv_SE`-ordlistan. Platshållare av formen `%{…}` och GitLabs ikonmarkör `:warning:` togs bort ur stavningsindatan; separata kontroller verifierar att de finns kvar oförändrade i översättningarna.

Godtagna egennamn, tekniska termer och identifierare:

- `GitLab`, `GitLabs`, `Git`, `GitLab-hanterad`, `GitLab Duo Agent Platform`, `Artifact Central`, `OAuth`, `API`, `HTTP(S)`, `URL`, `X-GitLab-Organization-ID`
- `runner`, `runners`, `organization_id`, `replicableType`, `flow_name`, `iid`, `link_start`, `link_end`, `linkStart`, `linkEnd`, `exact`
- `gruppåtkomsttoken`, `projektåtkomsttoken`, `klientmetadatadokument`, `kodgranskningsflödet`

Svlang rapporterade ovanliga eller frekvenssaknade ord för produktnamn, API-identifierare och sammansättningar; naturlighetspoängen var 10/10 och skrivregelkollen hittade inga fel.

Den enda kvarvarande `l10n-lint`-varningen gäller mellanrummet före `!%{iid}` i texten om en sammanfogningsbegäran. `!` är GitLabs tekniska prefix för ID:n till sammanfogningsbegäranden och behölls tillsammans med platshållaren. Överföringsmeddelandena har samma svenska lydelse eftersom källtexterna är identiska; grupper respektive projekt framgår redan av omgivande kontext.
