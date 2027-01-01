# Unvanquished vote messages

Two Swedish vote messages were revised and submitted as a full PO file.
Both were verified by downloading the live Weblate export.

The game uses dollar-number substitutions and treats percent signs as
ordinary text. The implementation is in Daemon's
src/engine/qcommon/print_translated.h at
098642cee34262abc7c8216a75d947ae999cb126, the submodule revision pinned by
the inspected Unvanquished checkout. The wording preserves the three
substitutions and the required percentage.

The complete candidate passes msgfmt --check. Its two changed entries
also pass l10n-lint, svlang, Hunspell, terminology and translation-memory
checks. The source's c-format flag still incorrectly describes the game's
custom formatting syntax.
