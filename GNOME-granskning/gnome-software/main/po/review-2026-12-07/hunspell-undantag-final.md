# Hunspell-SV: verifierade ord i GNOME Software

Kontrollerad med den installerade svenska Hunspell-ordlistan (`hunspell -d sv_SE -l`) mot samtliga översatta aktiva strängar. Inga vanliga stavfel återstår. Flaggade former har kontrollerats i sitt sammanhang; de är produktnamn, identifierare, acceleratorfragment eller korrekta sammansättningar.

## Tekniska namn och värden

`Accounts` ingår i produktnamnet **GNOME Online Accounts**. Övriga namn och förkortningar är AppStream, BMC, CPU, DKMS, EOS, Flatpak, ME, MOK, OSTree, SDK, Shim-UEFI, Snap, TPM, URI, XDG och XFCE. `deb`, `flatpak`, `snap`, `flatpak:flathub`, `swcatalog`, `metainfo-`, `cache-`, `array`, `false`, `true`, `none`, `notify`, `installed`, `overview`, `updates`, `updated`, `root`, `href`, `PKTNAMN`, URL:er och värdena i kommandorads- och metadataexempel är identifierare eller källkodsvärden.

`Enroll`, `Yes` och `Reboot` i instruktionen för MOK-registrering är menyval på den externa startskärmen och har därför behållits exakt så att användaren kan hitta dem.

## Svenska sammansättningar och böjningar

Ordlistan saknar flera giltiga produktnamnskombinationer och sammansättningar, bland annat `akmods-nyckeln`, `AppStream-fil`, `AppStream-filer`, `AppStream-installationsprogram`, `BMC-uppdatering`, `CPU-mikrokodsuppdatering`, `DKMS-nyckeln`, `Flatpak-körtidsmiljöer`, `ME-uppdatering`, `MOK-lösenordet`, `MOK-registrering`, `multimediakodekar`, `Robotik`, `Shim-UEFI`, `Thunderbolt-styrenhetsuppdatering`, `tilläggskodekar`, `TPM-uppdatering`, `blodsskildringar`, `Gemenskapsbyggd`, `swcatalog-mapp` och `versättningswebbplats`.

## Acceleratorer och markup

Fragmenten `ppdatera`, `ppna`, `rta` och `vbryt` kommer från ord där GTK-acceleratorn markeras med understreck. `versättningswebbplats` är resten av `Ö_versättningswebbplats` efter samma markering. Ingen accelerator använder `_å`, `_ä` eller `_ö`. `href` och e-postadresser i `translator-credits` är markup/kredituppgifter, inte stavfel.

Rålistan med samtliga 67 flaggade poster finns i `hunspell-unrecognized-final.txt`.
