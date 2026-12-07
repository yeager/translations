# Godot Swedish completion — 2026-12-07

The five Godot Weblate components now report **100% translated and zero fuzzy entries**. The previously incomplete `godot-docs` component has 29,722/29,722 translated entries. The final complete PO was uploaded through the Weblate API, downloaded in full again and compared entry-by-entry with the upload.

| Component | Translated | Total | Fuzzy | Weblate failing checks |
|---|---:|---:|---:|---:|
| `godot` | 6,583 | 6,583 | 0 | 0 |
| `godot-docs` | 29,722 | 29,722 | 0 | 1,874 |
| `godot-class-reference` | 24,695 | 24,695 | 0 | 196 |
| `glossary` | 355 | 355 | 0 | 0 |
| `godot-properties` | 4,461 | 4,461 | 0 | 0 |

## Documentation review

- Downloaded the full PO, worked locally, and uploaded complete files via the Weblate API. The final full readback is byte-saved here; all 29,722 `msgid`/`msgstr` pairs match.
- Completed 725 previously empty entries and improved one existing entry. Asset terminology follows [the Godot project glossary](../../review-20261204/TERMINOLOGY.md): game-content `asset` → `tillgång`; Godot `Resource` → `resurs`; `Asset Store` → `Tillgångsbutik` as an editor label.
- Preserved RST targets, URLs, code identifiers, and button-role labels. `msgfmt --check --check-format` passes. Both new batches pass `l10n-lint` with zero errors and warnings. `svlang` rated the reviewed text 10/10; the `plugins` anglicism was replaced by `insticksmoduler`. Hunspell flags are product names, software identifiers, and established technical terms.
- Replaced `vägggeometri` with `geometri för golv och väggar`; the prose triple-letter audit finds no triple-`g` sequences.
- The full-catalog `l10n-lint` output has one `python-format` false positive for the LaTeX `\frac{...}{...}` equation and 305 warnings. `msgfmt` passes. This result is retained in `full-catalog-l10n-lint.txt`.
- Weblate reported 1,889 failing checks after the first full upload. After reviewing the returned failing-unit list and correcting markup/translation issues, it reports 1,874. Twelve checks still belong to strings in the reviewed set. Weblate's unit API response exposes only a failing boolean, not check names; the remaining units are listed in `remaining-12-weblate-checks.json` for follow-up. Seven include `:button:` labels verified against the fully translated Godot editor catalog.

No branch or pull request was created. These files were committed directly to `main`.
