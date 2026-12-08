# Gitte main — källkontext för batch 010

Källkod verifierad mot revision `c2f0604c462d689528090d9a1412c9ed15212ffe` på upstream `main` (senaste `ls-remote` den 2026-12-08).

- `src/lfs_dialog.rs:172–176`: mönstren gäller Git LFS och exemplet `*.psd` är ett filnamnsmönster. `src/lfs_status.rs:59` visar tooltiptexten för LFS-varningen.
- `src/macos/cli_helper.rs:71–127`: `gitte` är ett terminalkommando; `/usr/local/bin/gitte`, `~/.local/bin`, `PATH` och `<path>` är tekniska värden. Kommandot och sökvägarna behålls, medan metavariabeln översätts till `<sökväg>`.
- `src/macos/menubar.rs:128–161` och `src/shortcuts_dialog.rs:75–112`: genvägsetiketter för köade/oköade ändringar, diff, fokus, amend och stash. `src/commit_area.rs:225–233, 645–660` visar att Amend växlar läget för att ändra den senaste incheckningen.
- `src/menus.rs:83` använder rekursiv genomsökning av ospårade kataloger. `src/pull_dialog.rs:57–59` beskriver Pull som att hämta ändringar från fjärrarkivet och integrera dem i aktuell gren.

## Terminologistöd

- GNOME-TM hade `Pull` → `Hämta`; källkodens beskrivning visar att det utelämnar integreringen, så batchen använder `Hämta och integrera`.
- GNOME-TM hade `Push` → `Sänd`; Gitte använder också formuleringen ”skicka upp”, så batchen använder `Skicka upp`.
- GNOME-TM hade `Stash`-formuleringar med ”Stasha”. Svenska Git-dokumentationen använder ”lägga undan” för `git stash`, vilket används i batchen: [Git — Lägga undan och städa](https://git-scm.com/book/sv/v2/Git-verktyg-L%C3%A4gga-undan-och-st%C3%A4da), [git-stash](https://git-scm.com/docs/git-stash/sv.html).
- [git-pull, svensk Git-dokumentation](https://git-scm.com/docs/git-pull/sv.html) beskriver kommandot som att hämta från och integrera med ett annat kodförråd.
