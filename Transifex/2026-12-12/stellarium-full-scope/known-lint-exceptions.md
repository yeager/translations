# QA exception notes

- Meteor radiant description source at `plugins/MeteorShowers/src/gui/MSConfigDialog.cpp` has a source-side malformed final `</dt>` instead of `</dd>`. Swedish translation uses valid `<dd>...</dd>` markup.
- Several `{label}` strings are dynamically converted to HTML links by Stellarium C++ code (`HelpDialog.cpp`, `StelModuleMgr.cpp`, `TelescopeDialog.cpp`); `no-python-brace-format` marks the PO entries as non-Python format strings.
- `%1`…`%4` are Qt placeholders, including cases immediately followed by `here`; the related PO entries use `qt-format`.
- `svlang skrivregler` flags `bbb`, `ccc`, `ddd` within the literal IP sample `aaa.bbb.ccc.ddd`; these are intentional placeholders, not Swedish words.

## Current QA counts

`l10n-lint` checked 11 PO files (11807 entries): 2 errors and 115 warnings. Both errors are the HTML mismatch in the meteor radiant source block described above.
