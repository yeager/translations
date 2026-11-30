# Hunspell-sv: dokumenterade undantag

Kontrollerna kördes med `hunspell -d sv_SE -l` på samtliga svenska måltexter. De här träffarna är tekniska identifierare, produktnamn eller korrekta facktermer/sammansättningar som saknas i systemordlistan.

## libosinfo

- Kod, alternativ och standarder: `--list-config`, `--list-injection-methods`, `--list-profile`, `DIR`, `TYPE`, `URI`, `OSINFO`, `ISO9660`, `XPath`, `XSL`, `cloud-init`, `initrd`, `tree`, `treeinfo`, `keyinfo`.
- Korrekt fackvokabulär och sammansättningar: `avatarformat`, `formatmask`, `nodmängd`, `textnod`, `startbart`, `molnavbildningen`, `installationsskriptmallen`, `installationsskriptprofil`, `installationsskriptprofiler`, `XSL-transformeringskontext`, `XSL-utdata`.

## osinfo-db-tools

- CLI-flaggor: `--dir`, `--local`, `--system`, `--user`.
- Tekniktermer och namn: `RNG`, `RNG-tolk`, `RNG-validering`, `libxml`, `osinfo-db`.

## osinfo-db

- Produktnamn: `Alpinelinux`, `Alpine Linux-projektet`, `Arch`, `Asianux`, `Circle`, `Fedoraprojektet`, `MIRACLE`, `NetBSD`, `NixOS`, `SUSE`.
- Officiella utgåvenamn: `CaaS`, `Desktop`, `Enterprise`, `Platform`, `Scientific`, `Unstable`.

Träffarna granskades manuellt; ingen oavsiktlig svensk felstavning lämnades kvar.
