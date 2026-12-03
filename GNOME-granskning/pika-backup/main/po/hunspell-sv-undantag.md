# Hunspell-sv-undantag — Pika Backup main/po

Kontrollerat med `/usr/bin/hunspell -d sv_SE -l`. Alla flaggade poster har granskats i sammanhang; de är produktnamn, personnamn, protokoll, markup, lösenordsexempel, acceleratorfragment eller giltiga svenska sammansättningar.

- **Produktnamn och personer:** `BorgBackup`, `BorgBackup-dokumentationen`, `BorgBackup-kompatibelt`, `BorgBackup-mönster`, `BorgBackup-programvaran`, `BorgBackup-versionen`, `BorgBackup-stöd`, `BorgBackup.`, `Small Mammal Collective`, `Sophie Herold`, `Fina Wilke`, `Åke Engelbrektson`.
- **Protokoll, filsystem och komponentnamn:** `Ext4`, `NTFS`, `SMB`, `SFTP`, `Flatpak`, `xdg-desktop-portal`, `secret` (del av det etablerade tekniska namnet “secret service”).
- **Markup och kodfragment:** `href`, `tt`, `Bash`, `ABORTED`, `COMPLETED`, `FAILED` (statusvärden/kod i källtext), `aaa`, `abcabc` (lösenordsexempel).
- **Svenska sammansättningar och facktermer:** `Bash-kommandona`, `Dataintegritetskontroll`, `dataintegritetskontroll`, `Flatpak-programinstallationer`, `Pikor`, `SFTP-nätverksresurser`, `Skalkommando`, `Skalkommandon`, `skalkommando`, `skalstil`, `säkerhetskopiearkiv`, `säkerhetskopieringsdisk`, `säkerhetskopieringsdisken`, `årsarkiv`.
- **Acceleratorfragment:** `Sä`, `kerhetskopiera`, `ndra`, `nslut`, `vbryt`. De uppstår när Hunspell får acceleratormarkören `_` separerad från knapptexten, till exempel `_Säkerhetskopiera`.
- **Interpunktion som fastnar i token:** `BorgBackup.`, `BorgBackup-programvaran.`, `BorgBackup-stöd.`, `Ext4.`, `dataintegritetskontroll.`, `xdg-desktop-portal.` och `SMB-`.

Inga oidentifierade stavfel återstår.
