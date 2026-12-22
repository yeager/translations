# Review notes — Balancia batch 0027

Reviewed all 100 rows in the current Weblate empty-unit queue against the saved Weblate English catalog, component source and relevant upstream React/TypeScript code at commit `f8d01713d327ca6d95ffa49155afbeca828d57c8`. The batch covers group membership, balances, expenses, share statistics, activity and compact status labels. Existing Swedish vocabulary for `utgift`, `post`, `andel`, `saldo`, `återbetalning` and `reglera` was checked in the local working catalog.

`entries` is rendered as records in the member ledger; `poster` follows the app’s current Swedish wording. Financial `share` means `andel`, not the verb `dela`. Exact TM suggestions for `Share` and `Position` were rejected in favor of `Andel` and `Saldo` based on the table and balance components. `shareFootnote` keeps the ICU `select`/`selectordinal` branches and uses Swedish ordinal suffixes (`:a`, `:e`). `3m` is a visible date-range label and is localized as `3 mån`; `1y` becomes `1 år`.

The full-file `svlang check` reports one anglicism, `scope`, which is an ICU argument name in an existing source string and must remain unchanged. It also flags a 41-word nested ICU `shareFootnote` as long and punctuation around the preserved `number, ::.0` format skeleton; these are syntax/structure warnings, not misspellings or malformed text. The delta writing-rule and anglicism runs are clean.

This component remains locked by Weblate (`auto_lock_error: true`). The translation delta is prepared locally and was not uploaded. The latest API recheck confirms the same 100 strings remain empty and unchanged.

The full-file structural comparison found one pre-existing defect in `inviteLink.unclaimed`: the Swedish singular branch used `#` although the source branch contains the literal text `1 person`. It was corrected to `1 person har inget konto ännu`. The correction is not on Weblate; it remains part of the local 101-entry delta pending unlock. Whole-file structural checks now pass with no new issues.
