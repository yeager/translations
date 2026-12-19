# Stavnings- och lintundantag

- `appkatalog` är en korrekt svensk sammansättning för Nextclouds katalog över appar men saknas i den installerade Hunspell-ordlistan. Den behålls eftersom målet är en katalog, inte en betald butik.
- Produkt- och kodnamn (QOwnNotesAPI, Nextcloud, ownCloud, CalDAV, Markdown, qownnotes, Dropbox, Syncthing, Resilio Sync, GitHub) har granskats och filtrerats från stavningsindata.
- `l10n-lint` ger två avsiktliga varningar: `protected-markup-content` gäller den användarsynliga etiketten `Apps page` som översatts till `Appar` inne i `<strong>`-markup; `url-preservation` gäller den människoläsbara exempelplatshållaren `<your-cloud-domain>` som översatts till `<din-domän>`. `https://`, `/settings/apps`, alla faktiska href-adresser och kodvärdet `qownnotes` är oförändrade.
- `svlang` kördes per sträng efter borttagning av markup/kod. Skrivregler och anglicismkontroller passerade för alla 18. Fyra skiljeteckensflaggar från den rensade projektionen beror på markup nära avslutande skiljetecken; råa översättningar har ingen mellanslag före punkt/kolon.
