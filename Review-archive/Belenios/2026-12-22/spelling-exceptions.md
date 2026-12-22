# Hunspell exceptions — Belenios Swedish, 2026-12-22

These are intentional project vocabulary or exact technical text, not ordinary misspellings:

- Product and algorithm names: Belenios, Condorcet, Schulze, STV, TieWin and TieLose.
- Technical input-format field names: `address`, `username`, and `weight`. The administrator help text documents these exact comma-separated field names accepted by the app; translating them would break the example.
- Technical filenames and extensions: `creds.txt`, `voters.txt`, and `.png`.
- Swedish compounds built from those names: e.g. `CAS-server`, `Belenios-server`, and `Belenios-val`.
- `Majoritetsdom` is the project glossary term for “Majority Judgment”; it was added in the voter UI correction.

The `duplicate-words` linter warning in the administrator component is a false positive caused by repeated literal `address` in its documented input syntax. No other Hunspell findings were identified as misspellings.
