# Hunspell-undantag — system-admin-guide

`hunspell-sv` flaggade främst material som inte är svensk löptext. Dessa typer godkändes som kontextbundna undantag efter manuell kontroll:

- GNOME- och programnamn: GNOME Shell, Nautilus, Firefox, gedit, PulseAudio, Cisco och AccountsService.
- Kommandon, verktyg och protokoll: `dconf`, `gsettings`, `localectl`, `chmod`, `chown`, `polkit`, XKB, VPN, MIME, NFS och Xsession.
- Konfigurationsnycklar, filnamn, sökvägar, MIME-strängar, UUID:er, kodvärden och exempeladresser.
- Svenska sammansättningar som saknas i ordlistan men är begripliga och konsekventa i sammanhanget: `förkonfigurerar`, `kickstartkommandot`, `nyckelfilsbakände`, `nyckelfilskatalog`, `ompartitionering`, `skärmdimning`, `standardfavoritprogram` och `översiktsvy`.

Detta är dokumenterade undantag, inte automatiska ordlisteändringar. Inga ord lades till i `hunspell-sv` enbart för den här katalogen.
