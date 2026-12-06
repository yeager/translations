# Svensk lokalisering i Flathubs 100 populäraste appar

Datum för uttag: 2026-12-06. Rangordningen hämtades från Flathubs publika `/api/v2/collection/popular`; API:t returnerar listan efter popularitet och visar `installs_last_month`. Antalet i tabellen är senaste månadens installationer, inte livstidsnedladdningar. Flathubs statistik omfattar hämtningar och uppdateringar, så installationstalet ska inte tolkas som unika användare. Alla appar i top 100 är med. Listan avser sorteringen “popular” (inte en officiell topplista efter nedladdningsantal); installationstalet är ett separat fält i API-svaret.

## Resultat och metod

Jag räknar en översättning som “bra” endast när en aktuell svensk katalog/täckningsgrad har kontrollerats. Tidigare arbete redovisas separat som “Tidigare arbete finns”. Flathub AppStream saknar översättningsgrad. Åtta GNOME-appar förekommer i listan. På användarens instruktion ändras inga GNOME-projekt; jag visar endast deras offentligt publicerade l10n-statistik som läsdata. För övriga appar kontrollerades om det finns tidigare dokumentation i yeager/translations; tidigare arbete markeras separat och räknas inte som ny kvalitetsbedömning. “Ej bedömd” betyder att denna kontroll inte fastställer kvalitet eller frånvaro av svenska.

Läsdata från [Damned Lies](https://l10n.gnome.org/languages/sv/gnome-49/ui/): Bazaar 100%, Resources 99% (1 luddig), Image Viewer/Loupe 97% (4 luddiga, 3 saknade), Camera/Snapshot 100%, Shortwave 100%, Calculator 98% (9 luddiga, 3 saknade), Disk Usage Analyzer/Baobab 100%, Document Viewer/Papers 96% (13 luddiga, 3 saknade). Inga GNOME-kataloger har ändrats eller skickats in.

## Samtliga 100

| # | App | App-ID | Installationer senaste månaden | Svensk l10n-status | Täckning / antal | Evidens / kommentar |
|---:|---|---|---:|---|---:|---|
| 1 | Firefox | `org.mozilla.firefox` | 211 319 | Ej bedömd | Ej verifierat | Kräver kontroll av aktuell svensk katalog/UI; AppStream saknar täckningsgrad. |
| 2 | Sober | `org.vinegarhq.Sober` | 203 028 | Ej bedömd | Ej verifierat | Kräver kontroll av aktuell svensk katalog/UI; AppStream saknar täckningsgrad. |
| 3 | Google Chrome | `com.google.Chrome` | 172 546 | Ej bedömd | Ej verifierat | Kräver kontroll av aktuell svensk katalog/UI; AppStream saknar täckningsgrad. |
| 4 | Discord | `com.discordapp.Discord` | 155 490 | Ej bedömd | Ej verifierat | Kräver kontroll av aktuell svensk katalog/UI; AppStream saknar täckningsgrad. |
| 5 | Brave | `com.brave.Browser` | 155 130 | Ej bedömd | Ej verifierat | Kräver kontroll av aktuell svensk katalog/UI; AppStream saknar täckningsgrad. |
| 6 | Bottles | `com.usebottles.bottles` | 127 146 | Tidigare arbete finns | Ej omgranskad här | Full svensk granskning/diff sparad (Bottles). [Backup](https://github.com/yeager/translations/tree/main/Bottles) |
| 7 | Spotify | `com.spotify.Client` | 107 052 | Ej bedömd | Ej verifierat | Kräver kontroll av aktuell svensk katalog/UI; AppStream saknar täckningsgrad. |
| 8 | Bazaar | `io.github.kolunmi.Bazaar` | 105 705 | Bra | 100% | 805 översatta [Damned Lies, läsdata](https://l10n.gnome.org/module/bazaar/); inga ändringar gjorda. |
| 9 | VLC | `org.videolan.VLC` | 97 755 | Tidigare arbete finns | Ej omgranskad här | Transifex-granskning sparad; 18 resurser kontrollerade och då 0 saknade (VLC, 2026-11-03). [Backup](https://github.com/yeager/translations/tree/main/VLC) |
| 10 | Minder | `io.github.phase1geo.minder` | 96 711 | Ej bedömd | Ej verifierat | Kräver kontroll av aktuell svensk katalog/UI; AppStream saknar täckningsgrad. |
| 11 | Steam | `com.valvesoftware.Steam` | 90 011 | Ej bedömd | Ej verifierat | Kräver kontroll av aktuell svensk katalog/UI; AppStream saknar täckningsgrad. |
| 12 | Telegram | `org.telegram.desktop` | 88 191 | Ej bedömd | Ej verifierat | Kräver kontroll av aktuell svensk katalog/UI; AppStream saknar täckningsgrad. |
| 13 | Flatseal | `com.github.tchx84.Flatseal` | 86 894 | Tidigare arbete finns | Ej omgranskad här | Komplett granskning arkiverad; PR #917 inskickad (Flatseal). [Backup](https://github.com/yeager/translations/tree/main/Flatpak-L10n/Flatseal/2026-12-06) |
| 14 | OBS Studio | `com.obsproject.Studio` | 86 847 | Tidigare arbete finns | Ej omgranskad här | Crowdin-linjegranskning sparad (OBS Studio, 2026-11-15). [Backup](https://github.com/yeager/translations/tree/main/OBS-Studio) |
| 15 | Heroic | `com.heroicgameslauncher.hgl` | 86 719 | Tidigare arbete finns | Ej omgranskad här | Flera granskade deltan och tidigare arbete (Heroic). [Backup](https://github.com/yeager/translations/tree/main/Heroic-Games-Launcher) |
| 16 | ONLYOFFICE Desktop Editors | `org.onlyoffice.desktopeditors` | 74 830 | Ej bedömd | Ej verifierat | Kräver kontroll av aktuell svensk katalog/UI; AppStream saknar täckningsgrad. |
| 17 | Gear Lever | `it.mijorus.gearlever` | 72 987 | Ej bedömd | Ej verifierat | Kräver kontroll av aktuell svensk katalog/UI; AppStream saknar täckningsgrad. |
| 18 | LocalSend | `org.localsend.localsend_app` | 71 548 | Ej bedömd | Ej verifierat | Kräver kontroll av aktuell svensk katalog/UI; AppStream saknar täckningsgrad. |
| 19 | KiCad | `org.kicad.KiCad` | 68 465 | Ej bedömd | Ej verifierat | Kräver kontroll av aktuell svensk katalog/UI; AppStream saknar täckningsgrad. |
| 20 | Extension Manager | `com.mattjakeman.ExtensionManager` | 66 988 | Ej bedömd | Ej verifierat | Kräver kontroll av aktuell svensk katalog/UI; AppStream saknar täckningsgrad. |
| 21 | Prism Launcher | `org.prismlauncher.PrismLauncher` | 65 902 | Tidigare arbete finns | Ej omgranskad här | Svensk komplettering och live-status sparad (Prism Launcher). [Backup](https://github.com/yeager/translations/tree/main/PrismLauncher) |
| 22 | LibreOffice | `org.libreoffice.LibreOffice` | 59 096 | Ej bedömd | Ej verifierat | Kräver kontroll av aktuell svensk katalog/UI; AppStream saknar täckningsgrad. |
| 23 | Visual Studio Code | `com.visualstudio.code` | 58 836 | Ej bedömd | Ej verifierat | Kräver kontroll av aktuell svensk katalog/UI; AppStream saknar täckningsgrad. |
| 24 | Obsidian | `md.obsidian.Obsidian` | 58 268 | Tidigare arbete finns | Ej omgranskad här | Obsidian-översättningar granskade tidigare. [Backup](https://github.com/yeager/translations/tree/main/Obsidian) |
| 25 | PPSSPP | `org.ppsspp.PPSSPP` | 58 144 | Tidigare arbete finns | Ej omgranskad här | Svensk fil/PR #22321 arkiverad (PPSSPP). [Backup](https://github.com/yeager/translations/tree/main/PPSSPP) |
| 26 | RetroArch | `org.libretro.RetroArch` | 57 073 | Tidigare arbete finns | Ej omgranskad här | Många RetroArch-granskningar och status sparade. [Backup](https://github.com/yeager/translations/tree/main/RetroArch) |
| 27 | qBittorrent | `org.qbittorrent.qBittorrent` | 56 416 | Tidigare arbete finns | Ej omgranskad här | Satsvisa granskningar sparade (qBittorrent). [Backup](https://github.com/yeager/translations/tree/main/qBittorrent) |
| 28 | ProtonUp-Qt | `net.davidotek.pupgui2` | 55 147 | Ej bedömd | Ej verifierat | Kräver kontroll av aktuell svensk katalog/UI; AppStream saknar täckningsgrad. |
| 29 | Lutris | `net.lutris.Lutris` | 53 448 | Tidigare arbete finns | Ej omgranskad här | Full svensk granskning och status sparad (Lutris). [Backup](https://github.com/yeager/translations/tree/main/Lutris) |
| 30 | GNU Image Manipulation Program | `org.gimp.GIMP` | 52 752 | Ej bedömd | Ej verifierat | Kräver kontroll av aktuell svensk katalog/UI; AppStream saknar täckningsgrad. |
| 31 | LibreWolf | `io.gitlab.librewolf-community` | 51 028 | Ej bedömd | Ej verifierat | Kräver kontroll av aktuell svensk katalog/UI; AppStream saknar täckningsgrad. |
| 32 | Dolphin Emulator | `org.DolphinEmu.dolphin-emu` | 49 506 | Tidigare arbete finns | Ej omgranskad här | Tidigare arbete finns i Dolphin-mappen. [Backup](https://github.com/yeager/translations/tree/main/Dolphin) |
| 33 | Chromium Web Browser | `org.chromium.Chromium` | 46 246 | Ej bedömd | Ej verifierat | Kräver kontroll av aktuell svensk katalog/UI; AppStream saknar täckningsgrad. |
| 34 | Proton VPN | `com.protonvpn.www` | 46 044 | Ej bedömd | Ej verifierat | Kräver kontroll av aktuell svensk katalog/UI; AppStream saknar täckningsgrad. |
| 35 | Zen | `app.zen_browser.zen` | 45 779 | Ej bedömd | Ej verifierat | Kräver kontroll av aktuell svensk katalog/UI; AppStream saknar täckningsgrad. |
| 36 | ProtonPlus | `com.vysp3r.ProtonPlus` | 43 830 | Ej bedömd | Ej verifierat | Kräver kontroll av aktuell svensk katalog/UI; AppStream saknar täckningsgrad. |
| 37 | Mission Center | `io.missioncenter.MissionCenter` | 43 245 | Ej bedömd | Ej verifierat | Kräver kontroll av aktuell svensk katalog/UI; AppStream saknar täckningsgrad. |
| 38 | Bitwarden Password Manager | `com.bitwarden.desktop` | 41 421 | Tidigare arbete finns | Ej omgranskad här | Omfattande Bitwarden-granskningar sparade. [Backup](https://github.com/yeager/translations/tree/main/Bitwarden) |
| 39 | Stremio | `com.stremio.Stremio` | 39 794 | Ej bedömd | Ej verifierat | Kräver kontroll av aktuell svensk katalog/UI; AppStream saknar täckningsgrad. |
| 40 | Protontricks | `com.github.Matoking.protontricks` | 39 720 | Ej bedömd | Ej verifierat | Kräver kontroll av aktuell svensk katalog/UI; AppStream saknar täckningsgrad. |
| 41 | Fcitx 5 | `org.fcitx.Fcitx5` | 38 367 | Ej bedömd | Ej verifierat | Kräver kontroll av aktuell svensk katalog/UI; AppStream saknar täckningsgrad. |
| 42 | melonDS | `net.kuribo64.melonDS` | 36 980 | Ej bedömd | Ej verifierat | Kräver kontroll av aktuell svensk katalog/UI; AppStream saknar täckningsgrad. |
| 43 | Kdenlive | `org.kde.kdenlive` | 35 711 | Ej bedömd | Ej verifierat | Kräver kontroll av aktuell svensk katalog/UI; AppStream saknar täckningsgrad. |
| 44 | FreeTube | `io.freetubeapp.FreeTube` | 35 442 | Ej bedömd | Ej verifierat | Kräver kontroll av aktuell svensk katalog/UI; AppStream saknar täckningsgrad. |
| 45 | Vesktop | `dev.vencord.Vesktop` | 35 087 | Ej bedömd | Ej verifierat | Kräver kontroll av aktuell svensk katalog/UI; AppStream saknar täckningsgrad. |
| 46 | xemu | `app.xemu.xemu` | 34 981 | Ej bedömd | Ej verifierat | Kräver kontroll av aktuell svensk katalog/UI; AppStream saknar täckningsgrad. |
| 47 | Fedora Media Writer | `org.fedoraproject.MediaWriter` | 34 392 | Ej bedömd | Ej verifierat | Kräver kontroll av aktuell svensk katalog/UI; AppStream saknar täckningsgrad. |
| 48 | Bambu Studio | `com.bambulab.BambuStudio` | 34 157 | Ej bedömd | Ej verifierat | Kräver kontroll av aktuell svensk katalog/UI; AppStream saknar täckningsgrad. |
| 49 | Whatsie | `com.ktechpit.whatsie` | 34 006 | Ej bedömd | Ej verifierat | Kräver kontroll av aktuell svensk katalog/UI; AppStream saknar täckningsgrad. |
| 50 | RustDesk | `com.rustdesk.RustDesk` | 33 516 | Tidigare arbete finns | Ej omgranskad här | RustDesk-arbete sparat. [Backup](https://github.com/yeager/translations/tree/main/RustDesk) |
| 51 | Thunderbird | `org.mozilla.thunderbird` | 31 090 | Ej bedömd | Ej verifierat | Kräver kontroll av aktuell svensk katalog/UI; AppStream saknar täckningsgrad. |
| 52 | Krita | `org.kde.krita` | 30 524 | Ej bedömd | Ej verifierat | Kräver kontroll av aktuell svensk katalog/UI; AppStream saknar täckningsgrad. |
| 53 | Tor Browser Launcher | `org.torproject.torbrowser-launcher` | 30 140 | Ej bedömd | Ej verifierat | Kräver kontroll av aktuell svensk katalog/UI; AppStream saknar täckningsgrad. |
| 54 | PeaZip | `io.github.peazip.PeaZip` | 29 805 | Ej bedömd | Ej verifierat | Kräver kontroll av aktuell svensk katalog/UI; AppStream saknar täckningsgrad. |
| 55 | Microsoft Edge | `com.microsoft.Edge` | 29 421 | Ej bedömd | Ej verifierat | Kräver kontroll av aktuell svensk katalog/UI; AppStream saknar täckningsgrad. |
| 56 | FreeCAD | `org.freecad.FreeCAD` | 28 935 | Tidigare arbete finns | Ej omgranskad här | FreeCAD/Crowdin-arbete sparat. [Backup](https://github.com/yeager/translations/tree/main/FreeCAD) |
| 57 | PrimeHack | `io.github.shiiion.primehack` | 28 557 | Ej bedömd | Ej verifierat | Kräver kontroll av aktuell svensk katalog/UI; AppStream saknar täckningsgrad. |
| 58 | ScummVM | `org.scummvm.ScummVM` | 28 384 | Ej bedömd | Ej verifierat | Kräver kontroll av aktuell svensk katalog/UI; AppStream saknar täckningsgrad. |
| 59 | OrcaSlicer | `com.orcaslicer.OrcaSlicer` | 27 630 | Ej bedömd | Ej verifierat | Kräver kontroll av aktuell svensk katalog/UI; AppStream saknar täckningsgrad. |
| 60 | Moonlight | `com.moonlight_stream.Moonlight` | 27 592 | Ej bedömd | Ej verifierat | Kräver kontroll av aktuell svensk katalog/UI; AppStream saknar täckningsgrad. |
| 61 | Supermodel | `com.supermodel3.Supermodel` | 27 458 | Ej bedömd | Ej verifierat | Kräver kontroll av aktuell svensk katalog/UI; AppStream saknar täckningsgrad. |
| 62 | KeePassXC | `org.keepassxc.KeePassXC` | 26 558 | Tidigare arbete finns | Ej omgranskad här | KeePassXC-arbete sparat. [Backup](https://github.com/yeager/translations/tree/main/KeePassXC) |
| 63 | Easy Effects | `com.github.wwmm.easyeffects` | 26 550 | Ej bedömd | Ej verifierat | Kräver kontroll av aktuell svensk katalog/UI; AppStream saknar täckningsgrad. |
| 64 | Resources | `net.nokyan.Resources` | 26 391 | Bra | 99% | 394 översatta, 1 luddig [Damned Lies, läsdata](https://l10n.gnome.org/module/resources/); inga ändringar gjorda. |
| 65 | Fightcade | `com.fightcade.Fightcade` | 25 736 | Ej bedömd | Ej verifierat | Kräver kontroll av aktuell svensk katalog/UI; AppStream saknar täckningsgrad. |
| 66 | chiaki-ng | `io.github.streetpea.Chiaki4deck` | 25 725 | Ej bedömd | Ej verifierat | Kräver kontroll av aktuell svensk katalog/UI; AppStream saknar täckningsgrad. |
| 67 | ZapZap | `com.rtosta.zapzap` | 25 504 | Ej bedömd | Ej verifierat | Kräver kontroll av aktuell svensk katalog/UI; AppStream saknar täckningsgrad. |
| 68 | Blender | `org.blender.Blender` | 24 899 | Tidigare arbete finns | Ej omgranskad här | Blender-arbete sparat. [Backup](https://github.com/yeager/translations/tree/main/Blender) |
| 69 | Signal Desktop | `org.signal.Signal` | 24 632 | Ej bedömd | Ej verifierat | Kräver kontroll av aktuell svensk katalog/UI; AppStream saknar täckningsgrad. |
| 70 | Video Downloader | `com.github.unrud.VideoDownloader` | 24 411 | Ej bedömd | Ej verifierat | Kräver kontroll av aktuell svensk katalog/UI; AppStream saknar täckningsgrad. |
| 71 | HandBrake | `fr.handbrake.ghb` | 23 683 | Ej bedömd | Ej verifierat | Kräver kontroll av aktuell svensk katalog/UI; AppStream saknar täckningsgrad. |
| 72 | Zoom | `us.zoom.Zoom` | 23 486 | Ej bedömd | Ej verifierat | Kräver kontroll av aktuell svensk katalog/UI; AppStream saknar täckningsgrad. |
| 73 | Jellyfin Desktop | `org.jellyfin.JellyfinDesktop` | 23 279 | Ej bedömd | Ej verifierat | Kräver kontroll av aktuell svensk katalog/UI; AppStream saknar täckningsgrad. |
| 74 | Wine | `org.winehq.Wine` | 23 108 | Tidigare arbete finns | Ej omgranskad här | Wine-arbete sparat. [Backup](https://github.com/yeager/translations/tree/main/Wine) |
| 75 | Impression | `io.gitlab.adhami3310.Impression` | 22 951 | Ej bedömd | Ej verifierat | Kräver kontroll av aktuell svensk katalog/UI; AppStream saknar täckningsgrad. |
| 76 | Thunderbird ESR | `org.mozilla.thunderbird_esr` | 22 758 | Ej bedömd | Ej verifierat | Kräver kontroll av aktuell svensk katalog/UI; AppStream saknar täckningsgrad. |
| 77 | Epic Games Launcher | `com.epicgames.launcher` | 21 946 | Ej bedömd | Ej verifierat | Kräver kontroll av aktuell svensk katalog/UI; AppStream saknar täckningsgrad. |
| 78 | Image Viewer | `org.gnome.Loupe` | 21 664 | Nästan komplett | 97% | 241 översatta, 4 luddiga, 3 oöversatta [Damned Lies, läsdata](https://l10n.gnome.org/module/loupe/); inga ändringar gjorda. |
| 79 | Vinegar | `org.vinegarhq.Vinegar` | 21 647 | Ej bedömd | Ej verifierat | Kräver kontroll av aktuell svensk katalog/UI; AppStream saknar täckningsgrad. |
| 80 | PCSX2 | `net.pcsx2.PCSX2` | 21 483 | Tidigare arbete finns | Ej omgranskad här | PCSX2/Crowdin-arbete sparat. [Backup](https://github.com/yeager/translations/tree/main/PCSX2) |
| 81 | Minecraft Bedrock Launcher | `io.mrarm.mcpelauncher` | 21 049 | Ej bedömd | Ej verifierat | Kräver kontroll av aktuell svensk katalog/UI; AppStream saknar täckningsgrad. |
| 82 | PortProton | `ru.linux_gaming.PortProton` | 20 914 | Ej bedömd | Ej verifierat | Kräver kontroll av aktuell svensk katalog/UI; AppStream saknar täckningsgrad. |
| 83 | Camera | `org.gnome.Snapshot` | 20 755 | Bra | 100% | 97 översatta [Damned Lies, läsdata](https://l10n.gnome.org/module/snapshot/); inga ändringar gjorda. |
| 84 | VSCodium | `com.vscodium.codium` | 20 493 | Ej bedömd | Ej verifierat | Kräver kontroll av aktuell svensk katalog/UI; AppStream saknar täckningsgrad. |
| 85 | Warehouse | `io.github.flattool.Warehouse` | 20 463 | Ej bedömd | Ej verifierat | Kräver kontroll av aktuell svensk katalog/UI; AppStream saknar täckningsgrad. |
| 86 | Sunshine | `dev.lizardbyte.app.Sunshine` | 20 347 | Ej bedömd | Ej verifierat | Kräver kontroll av aktuell svensk katalog/UI; AppStream saknar täckningsgrad. |
| 87 | Audacity | `org.audacityteam.Audacity` | 20 075 | Tidigare arbete finns | Ej omgranskad här | Svensk Audacity 4-granskning sparad. [Backup](https://github.com/yeager/translations/tree/main/Audacity) |
| 88 | Inkscape | `org.inkscape.Inkscape` | 19 816 | Tidigare arbete finns | Ej omgranskad här | Inkscape 1.4/master-granskningar sparade. [Backup](https://github.com/yeager/translations/tree/main/Inkscape) |
| 89 | Minecraft Launcher | `com.mojang.Minecraft` | 19 663 | Ej bedömd | Ej verifierat | Kräver kontroll av aktuell svensk katalog/UI; AppStream saknar täckningsgrad. |
| 90 | Shortwave | `de.haeckerfelix.Shortwave` | 19 538 | Bra | 100% | 182 översatta [Damned Lies, läsdata](https://l10n.gnome.org/module/shortwave/); inga ändringar gjorda. |
| 91 | Calculator | `org.gnome.Calculator` | 19 321 | Nästan komplett | 98% | 784 översatta, 9 luddiga, 3 oöversatta [Damned Lies, läsdata](https://l10n.gnome.org/module/gnome-calculator/); inga ändringar gjorda. |
| 92 | CurseForge | `com.overwolf.curseforge` | 19 153 | Ej bedömd | Ej verifierat | Kräver kontroll av aktuell svensk katalog/UI; AppStream saknar täckningsgrad. |
| 93 | Disk Usage Analyzer | `org.gnome.baobab` | 18 955 | Bra | 100% | 78 översatta [Damned Lies, läsdata](https://l10n.gnome.org/module/baobab/); inga ändringar gjorda. |
| 94 | Faugus | `io.github.Faugus.faugus-launcher` | 18 865 | Ej bedömd | Ej verifierat | Kräver kontroll av aktuell svensk katalog/UI; AppStream saknar täckningsgrad. |
| 95 | Pinta | `com.github.PintaProject.Pinta` | 18 736 | Tidigare arbete finns | Ej omgranskad här | Pinta-kataloggranskning sparad. [Backup](https://github.com/yeager/translations/tree/main/Pinta) |
| 96 | Hidamari | `io.github.jeffshee.Hidamari` | 18 643 | Ej bedömd | Ej verifierat | Kräver kontroll av aktuell svensk katalog/UI; AppStream saknar täckningsgrad. |
| 97 | Ungoogled Chromium | `io.github.ungoogled_software.ungoogled_chromium` | 18 437 | Ej bedömd | Ej verifierat | Kräver kontroll av aktuell svensk katalog/UI; AppStream saknar täckningsgrad. |
| 98 | PDF Arranger | `com.github.jeromerobert.pdfarranger` | 18 152 | Ej bedömd | Ej verifierat | Kräver kontroll av aktuell svensk katalog/UI; AppStream saknar täckningsgrad. |
| 99 | Document Viewer | `org.gnome.Papers` | 18 103 | Bristfällig | 96% | 477 översatta, 13 luddiga, 3 oöversatta [Damned Lies, läsdata](https://l10n.gnome.org/module/papers/); inga ändringar gjorda. |
| 100 | LACT | `io.github.ilya_zlobintsev.LACT` | 17 994 | Ej bedömd | Ej verifierat | Kräver kontroll av aktuell svensk katalog/UI; AppStream saknar täckningsgrad. |

## Tidigare granskning som återanvändes

GitHub-backup kontrollerades mot den uppdaterade `main` 2026-12-06. Exakta tidigare projekt och backupmappar finns i [`REVIEWED-BACKUP-INDEX.md`](REVIEWED-BACKUP-INDEX.md). De räknas inte som ny granskning i denna kontroll.

## Begränsningar

Den här inventeringen avgör inte om ej bedömda appar saknar svensk l10n. Många tillverkare erbjuder externa eller inbyggda översättningar utan procenttal i Flathub; i de fallen krävs separat hämtning av aktuella kataloger eller kontroll i översättningsplattformen. Rangordningen är API:ts aktuella popularitetslista, inte en långsiktig eller livstidsrankning.
