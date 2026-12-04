# Hunspell-SV — granskade undantag

Katalogen kontrollerades med `hunspell -d sv_SE -l`. Efter att stavfelet `förebereda` och tre kvarlämnade engelska ord rättats återstår 86 unika Hunspell-träffar. De är inte stavfel:

- **Produktnamn, protokoll och tekniska format:** AppStream, Flatpak, OSTree, XDG, MIME, URI, SDK, XFCE, BMC, CPU, DKMS, TPM, MOK, EOS, GNOME Online Accounts, `deb`, `rpm`, `snap` och `flatpak:flathub`.
- **Svenska sammansättningar och böjningar:** AppStream-filer, multimediakodekar, tilläggskodekar, akmods-nyckel, DKMS-nyckel, mellanläggs-UEFI, root-användaren, temporärlagring, granskningsbar, gemenskapsbyggd, versättningswebbplats samt XDG-katalognamn som användarcacheundermapp och användarexekveringsmiljöundermapp.
- **Källkod, miljövariabler och literalvärden:** `HOME`, `PKTNAMN`, `swcatalog`, `cache-`, `metainfo-`, `sessions-`, `true`, `false`, `none`, `notify`, `updates`, `updated`, `installed`, `overview`, `Secure` och `Boot`.
- **Markup och acceleratorfragment:** `href` är HTML-attribut. Fragment som `ppna`, `ppdatera`, `rta`, `s-…uppdatering` och `versättningswebbplats` kommer från understrukna acceleratorer och kontrollerades mot hela strängen. Inga `_ä`, `_å` eller `_ö` används.

Övriga träffar i [den fullständiga listan](hunspell-unique-2026-12-04.txt) är identifierare, namn eller korrekta sammansättningar i samma kategorier. Ingen olöst stavningsanmärkning återstår.
