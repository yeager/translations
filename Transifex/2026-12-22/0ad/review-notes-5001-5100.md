# 0 A.D. Swedish review notes: rows 5001–5100

- **5007:** Rephrased `build limit` as `Gränsen för byggandet av … har nåtts` for natural Swedish without an unverified compound.
- **5020–5021:** Corrected the speed ladder: `Slow` is `Långsam` and `Leisurely` is `Maklig`; the previous wording shifted both levels.
- All 100 source/target rows and plural forms were inspected. All 100 translations were read back from Transifex API. Ending punctuation matches the source for every form.
- QA: l10n-lint found 0 errors and 0 warnings after each setting received a unique PO context; three placeholder-boundary notices are informational. `msgfmt --check` compiled all 100 translated messages. svlang writing/punctuation and anglicism checks passed.
- Edited rows have `reviewed=false` in Transifex because the current API token cannot set reviewer status.
