# Balancia batch 0037 local review

Date: 2026-12-22. Project `balancia`, component `messages` (nested JSON).

## Preflight and activity

Fresh Weblate API checks before review: current project/component list, Swedish statistics, workflow and source queue. `messages` remains locked (`locked=true`, `auto_lock_error=true`); workflow API returned 404 and repository API 403. Swedish stats: 1,828/3,656 translated (50%), 0 fuzzy, 23 failing checks. Latest release is v3.1.0, published 2026-12-15; upstream main commit `f8d01713d327ca6d95ffa49155afbeca828d57c8` is dated 2026-12-21.

## Review

Reviewed 100 current empty strings (positions 3132–3231): voice consent/results, payment-method labels, payout details and validation, Swiss QR-bill and EPC Girocode guidance. Consulted current voice consent, payout form/input, examples, field validation and QR implementation source files at the current upstream commit. Added 100 translations; corrected 0 existing translations. Local progress is 3,228/3,656 translated, with 428 empty. Postflight confirmed all 100 IDs, contexts and sources still match; server targets remain empty and non-fuzzy. No upload was attempted while locked.

Visible examples were localized (`you@example.com` → `du@exempel.se`, `@you` → `@du`, `paypal.me/you` → `paypal.me/du`) while the actual PayPal domain and runtime interpolation names remain intact. Payment/network names and technical standards remain unchanged.

## Validation

- `msgfmt --check`: passes with complete PO headers.
- Delta and full `l10n-lint` without `--gtk`: 0 errors, 0 warnings. The full catalog check disables only the expected missing-translation rule.
- JSON parse and custom comparisons: no placeholder, ICU selector/branch, markup, URL, accelerator, percent, newline or boundary-whitespace mismatches.
- `svlang` writing rules, anglicism scan and consistency pass. Per-string naturalness: 10.0/10 average and minimum, no low-score strings.
- Hunspell exceptions documented in `hunspell-exceptions-0037.md`. Parsed the full Swedish FOSS TBX and manually inspected 14 exact-source matches. All 28 exact Swedish TM candidates from GNOME, Crowdin and Weblate were reviewed individually; none was accepted automatically. The Weblate glossary is empty.

Gitleaks scanned the archive and found no leaks.

## Blocker

The Weblate repository rebase conflict still locks this component. Reviewed files and reports are archived locally and on `yeager/translations` main. Upload and server readback remain blocked until the maintainer resolves the conflict and unlocks `messages`.
