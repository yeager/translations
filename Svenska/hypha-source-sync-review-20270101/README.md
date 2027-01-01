# Hypha – svensk katalog synkroniserad mot källkoden

Källrevision e878bd2d504d524f41b0a6b767953b6dd8f3471c innehåller två nya texter om inbjudningar med flera konton för samma e-postadress. Den gamla texten ”Verify Email” finns i Weblate-exporten men saknas i aktuell källmall och kod. ”Verify email” är en annan, fortfarande använd text.

source.pot är projektets källmall. candidate-sv.po innehåller alla 2 243 aktiva källposter. De 2 241 gemensamma översättningarna bevarades och de två nya texterna översattes. Den borttagna posten finns kvar i original.po som underlag.

Msgfmt passerade för kandidaten. L10n-lint och svlangs konsekvenskontroll kördes för hela katalogen. Svlangs skrivregler och svengelska, hunspell-sv, svensk FOSS-terminologi och svenska översättningsminnen användes för de nya texterna. verification.json redovisar jämförelsen.

Kandidaten skickades inte till Weblate. De två nya källposterna saknas i den aktuella Weblate-exporten. Weblates källmall behöver synkroniseras innan översättningarna kan importeras där. Projektets bidragsanvisningar hänvisar till Weblate för översättningar.
