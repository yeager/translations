# Solitaire

An app to play patience games, designed for the GNOME Desktop

This project follows [GNOME's Code of Conduct](https://wiki.gnome.org/Foundation/CodeOfConduct).

### Wishlist:
 * Add sounds
 * Add animations
 * Implement more games

## Try it out
### Install from Flathub

Go to [Solitaire's Flathub Page](https://flathub.org/apps/org.gnome.gitlab.wwarner.Solitaire)
and find the 'Install' button.

### Download and Install a CI artifact (x86_64 only)

If you have an x86_64 machine, you can download and install a CI artifact:
```bash
curl https://gitlab.gnome.org/api/v4/projects/34657/jobs/artifacts/main/raw/org.gnome.gitlab.wwarner.Solitaire.Devel.flatpak?job=flatpak@x86_64 --output solitaire.flatpak
flatpak install solitaire.flatpak
```
This requires you to manually update by uninstalling, re-downloading, and installing.

### Build from source

Building and running using Foundry:

```bash
git clone https://gitlab.gnome.org/wwarner/Solitaire.git
cd solitaire
foundry run
```

# Adding a new game

New games are always welcome, the easiest way to make one is to copy one of the
games that already exist and modify it from there.

## Debugging

The best way to debug a game is to play it and watch for any issues, and print debugging anything suspicious.

There is a solver debugger that can be enabled with [this patch](https://gitlab.gnome.org/-/snippets/7895),
though it is not very easy to use.

## Help

If you need help, reach out at <willwwarner@proton.me>.

