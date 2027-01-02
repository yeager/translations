# Unvanquished Swedish menu parser verification

Compiled the tinygettext sources from Unvanquished v0.56.2
(2d316012059a412037c517bc289884c049443d5e) with a small filesystem adapter.
The parser detected Swedish in the installed catalog and returned the
expected Swedish translations for all 12 menu labels tested.

The same results were obtained with the current master parser. Msgfmt,
l10n-lint, svlang, Hunspell Swedish, Swedish TM and Swedish FOSS Terminology
were run on the focused catalog. Lint reported no errors or warnings.

This verifies catalog parsing in isolation. It does not establish that the
running game selected Swedish or loaded the intended package. No installation
was changed in this pass.

## Visual test

The installed 0.56.2 game was launched on an isolated Xvfb display with
SDL forced to X11 and a temporary home directory. The captured main menu
and initial language selection showed Swedish labels and Svenska selected.
See menu-test.png and visual-review.json. The game and Xvfb test processes
were stopped after capture. Match menus and remote-server packages were not
visually tested. The user's installation was left unchanged in this pass.

## Local match menu

A second isolated test opened the in-match menu on a local map. The screenshot
match-menu-test.png shows Swedish labels for the actions visible in the
reported menu. See match-visual-review.json for the observed labels.
Remote-server package behavior remains unverified. No user installation
changes were made.
