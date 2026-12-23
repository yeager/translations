# Hunspell-undantag — beekeeper-qt svenska

`hunspell -d sv_SE -l` gav 83 förekomster och 39 unika okända former i hela TS-filen. De granskade formerna är främst programmets namn (`beekeeper-qt`), tjänsten och daemonen `beesd`/`Bees`, Btrfs-termer och sammansättningar, alternativ och kommandoradsflaggor (`--algo`, `--compression-level`, `sudo`, `-czstd`, `mountpoint`, `defrag`), filsystemvärden och enheter (`UUID`, `MiB`, `GiB`), samt tangentbeteckningar (`Esc`, `F4`, `Tab`). Svensk böjning av produktnamn och tekniska termer bevaras där det är tydligt och etablerat.

Den ändrade strängen `CPU: %1 %` har ingen Hunspell-träff.
