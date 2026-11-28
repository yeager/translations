# GNOME Damned Lies — kontroll av insändningskön

Kontrollerad 2026-11-28T17:55:18.180407+00:00.

Kandidaterna är kataloger som rapporten tidigare markerat kompletta lokalt. Grenurvalet är endast `main`, `master` och `gnome-51`. API-åtgärden hämtades för varje tillgänglig aktivitetssida. `UploadTranslation` betyder att komponenten inte var reserverad och kunde ta emot en uppladdning vid kontrollen. En ny kontroll av statistik, POT och åtgärder krävs precis före varje inskickning.

| API-läge | Antal |
|---|---:|
| Uppladdningsåtgärd tillgänglig vid första kontrollen | 89 |
| Status `Translated`, ingen uppladdningsåtgärd (redan behandlad/ingen dublett) | 22 |
| Status `Translating`, endast kommentar möjlig (reserverad/pågående) | 2 |
| Ingen användbar API-åtgärd | 0 |
| API-fel | 1 |

## Uppladdningsbara vid kontrollen

Dessa är endast en urvalslista. De har inte alla fått sin senaste POT kontrollerad ännu; API läses på nytt före inskickning.

- accerciser/master/po
- amberol/main/po
- authenticator/master/po
- bazaar/main/po
- bijiben/master/po
- boatswain/main/po
- bustle/main/po
- calls/gnome-51/po
- calls/main/po
- citations/master/po
- console/main/po
- constrict/main/po
- curtail/main/po
- damned-lies/main/po
- eartag/main/po
- enter-tex/main/help
- eog-plugins/master/po
- extensions-web/master/po
- five-or-more/main/po
- folks/main/po
- four-in-a-row/master/po
- frogr/master/po
- g4music/master/po
- gcr/main/po
- gdk-pixbuf/master/po
- gdm/main/po
- ghex/master/po
- gnome-calculator/main/help
- gnome-2048/master/po
- gnome-applets/master/battstat-help
- gnome-applets/master/charpick
- gnome-applets/master/cpufreq
- gnome-bluetooth/master/po
- gnome-break-timer/master/po
- gnome-chess/main/help
- gnome-clocks/master/po
- gnome-connections/master/po
- gnome-contacts/main/po
- gnome-font-viewer/main/po
- gnome-keyring/main/po
- gnome-klotski/master/po
- gnome-logs/master/po
- gnome-mahjongg/main/po
- gnome-mines/main/po
- gnome-music/gnome-51/help
- gnome-music/main/po
- gnome-online-accounts/master/po
- gnome-power-manager/master/po
- gnome-robots/main/po
- gnome-shell-extensions/main/po
- gnome-sudoku/main/po
- gnome-taquin/master/po
- gnome-tetravex/master/po
- gnome-tweaks/master/po
- grilo-plugins/master/po
- gstreamer/main/plugins-good
- gupnp-tools/master/po
- gxml/master/po
- iagno/main/po
- identity/main/po
- key-rack/main/po
- keypunch/main/po
- krb5-auth-dialog/main/help
- libadwaita/main/po
- libgedit-gtksourceview/main/po
- libgedit-tepl/main/po
- libgsf/master/po
- localsearch/main/po
- loupe/main/help
- metacity/master/po
- moserial/master/po
- network-manager-sstp/master/po
- networkmanager-libreswan/main/po
- networkmanager-openvpn/main/po
- networkmanager-vpnc/main/po
- polari/main/help
- polari/main/po
- postr/master/po
- read-it-later/master/po
- refine/main/po
- schemes/main/po
- snapshot/main/po
- solitaire/main/po
- tinysparql/main/po
- warp/main/po
- xdg-desktop-portal-gnome/main/po
- zenity/master/po
- swell-foop/main/help
- quadrapassel/gnome-51/po

## Reserverade eller redan behandlade

- epiphany/main/po — Translated; ReserveForTranslation, WriteAComment
- evolution-data-server/master/po — Translated; ReserveForTranslation, WriteAComment
- flatpak/main/po — Translated; ReserveForTranslation, WriteAComment
- foundry/main/po — Translated; ReserveForTranslation, WriteAComment
- glib/main/po — Translated; ReserveForTranslation, WriteAComment
- gnome-color-manager/master/po — Translated; ReserveForTranslation, WriteAComment
- gnome-keysign/master/locale — Translated; ReserveForTranslation, WriteAComment
- gnome-terminal/master/po — Translated; ReserveForTranslation, WriteAComment
- gnome-text-editor/main/help — Translated; ReserveForTranslation, WriteAComment
- goffice/master/po — Translated; ReserveForTranslation, WriteAComment
- graphs/main/po — Translated; ReserveForTranslation, WriteAComment
- gtk-doc/master/help — Translated; ReserveForTranslation, WriteAComment
- meld/main/po — Translated; ReserveForTranslation, WriteAComment
- mutter/main/po — Translated; ReserveForTranslation, WriteAComment
- packagekit/main/po — Translated; ReserveForTranslation, WriteAComment
- podcasts/main/po — Translated; ReserveForTranslation, WriteAComment
- quadrapassel/main/po — Translated; ReserveForTranslation, WriteAComment
- rhythmbox/master/po — Translated; ReserveForTranslation, WriteAComment
- rygel/master/po — Translated; ReserveForTranslation, WriteAComment
- simple-scan/master/po — Translated; ReserveForTranslation, WriteAComment
- webkit/main/po — Translated; ReserveForTranslation, WriteAComment
- resources/main/po — Translated; ReserveForTranslation, WriteAComment
- shared-mime-info/master/po — Translating; WriteAComment
- papers/main/po — Translating; WriteAComment

## Saknar API-åtgärd / fel

- apps-for-gnome/main/po — None; None

Två kataloger hade inte vanliga `/vertimus/…`-aktivitetssidor och ingår inte i denna API-kontroll.


Efter den första kontrollen skickades `networkmanager-vpnc/main/po` in kl. 17:58 UTC. Den hade 60/0/0 mot senaste POT, en tillgänglig uppladdningsåtgärd och ingen reservation. Aktivitetskommentaren och sammanslagna aktiva PO-poster verifierades.


Efter första kontrollen har även `postr/master/po` skickats in kl. 18:08 UTC. 61/0/0, POT-hash verifierad och aktuell uppladdningsåtgärd bekräftad före uppladdning.


Efter första kontrollen skickades även `libgedit-gtksourceview/main/po` in kl. 18:18 UTC. 69/0/0, aktuell POT matchad och kommentaren verifierad.


`five-or-more/main/po` skickades in kl. 18:28 UTC efter ny kontroll; 72/0/0 och sammanslagna poster matchar.


`krb5-auth-dialog/main/help` skickades in 18:38 UTC. Alla 61 aktiva poster matchar senaste POT; API och sammanslagna poster är verifierade.

## Lägesräkning

Av de 89 kandidater som hade `UploadTranslation` vid första kontrollen har fem skickats in och verifierats (NetworkManager-vpnc, Postr, libgedit-gtksourceview, Five or More och krb5-auth-dialog). **84 återstår från den ursprungliga listan.** Åtgärder och aktuell POT kontrolleras på nytt precis före varje uppladdning, så detta är en köuppskattning, inte en garanti om oförändrad serverstatus.


`network-manager-sstp/master/po` skickades in kl. 18:48 UTC efter aktuell kontroll; 73/0/0, kommentaren och sammanslagna aktiva poster verifierades.

Efter `network-manager-sstp/master/po` skickades in kl. 18:48 UTC återstår **83 kandidater** från den ursprungliga listan med uppladdningsåtgärd, före ny statuskontroll.


`xdg-desktop-portal-gnome/main/po` skickades in kl. 18:58 UTC; 74/0/0 och sammanslagna aktiva poster verifierade. **82 kandidater** återstår från den ursprungliga gruppen med uppladdningsåtgärd, före ny kontroll.


`gnome-mines/main/po` skickades in kl. 19:08 UTC; 75/0/0 och sammanslagna aktiva poster verifierade. **81 kandidater** återstår från ursprungslistan med uppladdningsåtgärd, före ny kontroll.


`polari/main/help` skickades in kl. 19:18 UTC; 68/0/0 och sammanslagna aktiva poster verifierade. **80 kandidater** återstår från ursprungslistan med uppladdningsåtgärd, före ny kontroll.


`read-it-later/master/po` skickades in kl. 19:28 UTC; 70/0/0 och sammanslagna aktiva poster verifierade. **79 kandidater** återstår från ursprungslistan med uppladdningsåtgärd, före ny kontroll.


`loupe/main/help` skickades in kl. 19:38 UTC; API, kommentaren och sammanslagna poster bekräftar 78/0/0. **78 kandidater** återstår från ursprungslistan med uppladdningsåtgärd, före ny kontroll.


`gnome-music/gnome-51/help` skickades in kl. 19:48 UTC; 72/0/0 och sammanslagna aktiva poster verifierade. **78 kandidater** återstår från ursprungslistan med uppladdningsåtgärd, före ny kontroll.
