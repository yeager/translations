# Hunspell-undantag — welcome.gnome.org

`hunspell -d sv_SE` kördes mot alla 291 svenska strängar. Rålistan finns i `hunspell-unknown.txt`. Vid manuell kontroll var flaggningarna identifierare, namn eller avsiktliga engelska benämningar från gränssnitt och projekt:

- Produkt-, projekt- och tekniknamn: `GNOME`, `Adwaita`, `Builder`, `GTK`, `GLib`, `GIO`, `GJS`, `GitLab`, `Codeberg`, `Weblate`, `Flathub`, `Matrix`, `Rust`, `Sphinx`, `Jekyll`, `Outreachy`, `GSoC` och `Damned Lies`.
- Kommandon, filändelser och kodidentifierare: `git`, `gitg`, `cat`, `commit`, `push`, `fork`, `merge`, `remote`, `add`, `Code`, `.ssh`, `.pub`, `ssh-fork-url`, `generate-an-ssh-key-pair` och ankarnamn som `setting-up-gitlab`.
- Källans etiketter och officiella rubriker som måste kännas igen: `GNOME Nightly`, `Nightly`, `GNOME Newcomers`, `Needs`, `Google Summer of Code`, `Code`, `Passwords and Keys` samt `Home`/`End`.
- Webbplatsmetadata och tekniska markörer: `#i18n:gnome.org`, `---local community info---`, `&nbsp;` och URI-/domännamn.
- Svenska sammansättningar flaggas ibland vid bindestreck, exempelvis `-konto`, `-sidan`, `-filformatet`, `GNOMEs`, `Matrix-kanalen` och `Builder-programmet`.

Dessa undantag är inte felstavningar i svensk löptext. Etiketter och kommandon som visas på engelska har behållits där texten uttryckligen hänvisar till det faktiska gränssnittet eller identifieraren.
