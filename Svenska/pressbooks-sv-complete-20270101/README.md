# Pressbooks – komplett svenskt katalogförslag

Källrevisionen finns i revision.txt. Katalogen innehåller 1 634 poster. Förslaget fyller 1 326 tomma poster och reviderar 69 av de tidigare översättningarna. Alla 1 634 poster har nu värden, inklusive de 18 tidigare tomma pluralposterna.

prepare.py bygger hela pressbooks-sv_SE.po från current.po och tabellerna. changes.json redovisar nya och ändrade texter. Äldre översättningar utanför de 69 revideringarna har behållits.

## Kontroller
- Msgfmt med formatkontroll passerade. verify.py testade 1 431 gettext- och pluraluppslag för ändrade poster.
- audit-formats.py jämförde platshållare, HTML-taggar och webbadresser i hela katalogen. Inga skillnader hittades med de kontrollerade mönstren.
- L10n-lint gav 0 fel och 11 varningar för hela katalogen. Rapporten innehåller bland annat sammanfallande svenska pluralformer och skiljeteckensskillnader.
- Svlang, Hunspell, svensk FOSS-termbank och 15 svenska översättningsminnen användes som stöd. Träffarna omfattar tekniska namn, kod och språkliga förslag.
- Svenska saknar engelskans a/an-skillnad. Båda fristående artiklarna föreslås som ”en”. De bör följas upp tillsammans med ändringen av invitationsrollen i PR 4646. Den nuvarande engelska pluralnyckeln för exportjobb säger ”processed”, medan PR:n föreslår ”queued”.

## Status
Detta är ett komplett lokalt översättningsförslag. Det har inte laddats upp till Crowdin eller verifierats i ett körande WordPress. Automatiska kontroller bevisar inte att varje äldre formulering är semantiskt riktig. Projektets ordinarie katalog kan ändras innan import.

## PHP och pågående PR

En isolerad PHP 8.5.9-miljö med gettext körde 1 678 inbyggda uppslag och formatkontroller, inklusive pluralformer. native-php-test.py återskapar testet när den lokala PHP-miljön finns installerad i cachekatalogen.

pr4646-additions.po innehåller separata förslag för två nya etiketter och den ändrade pluralnyckeln i PR 4646. Fyra PHP-kontroller passerade för dessa förslag. De nya nycklarna ingår inte i dev-katalogen förrän projektets källextraktion har uppdaterats. Fullständig WordPress-körning har inte gjorts.

## WordPress översättningsläsare

WordPress 7.1.5:s egen WP_Translation_Controller och MO-läsare användes i en isolerad PHP-körning. Alla 1 670 uppslag, inklusive pluralformer och kontext, passerade. wordpress-runtime.json låser källrevision och kontrollsummor. Kör prepare-wp-runtime.py och sedan wordpress-test.py från katalogen för att upprepa testet.

Testet omfattar översättningsläsaren. WordPress, Pressbooks och databasen har inte startats som en komplett webbplats.

## Kontextgranskning av argument

Källrevisionens PHP-anrop kontrollerades för Thema-språkkoden, typsnittsnamnet och exportfilernas fäststatus. Översättningarna anpassades till de värden som faktiskt skickas in. native-php-test.php provar även dessa kombinationer. Se context-review.json.
