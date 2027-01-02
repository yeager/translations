# Hypha Swedish browser upload preparation

Downloaded the current Weblate Hypha Core Swedish PO. It contains 2,241 translated entries and no fuzzy entries. Reviewed the 62 entries returned by the live failing-check search. One permission message was clarified to distinguish the lead's exception from the normal approval requirement.

The complete candidate is hypha-sv-complete.po. Msgfmt passed with default-header warnings. The focused entry was checked with l10n-lint, svlang, Hunspell Swedish, Swedish TM and Swedish FOSS Terminology. L10n-lint reported two punctuation warnings because the source ends with a parenthesis and no full stop. This is a targeted review of flagged entries, not proof of complete manual review of all 2,241 entries.

Browser upload is pending. GitHub sign-in led to Weblate's legally binding terms acceptance screen, which requires the account holder's action. No upload was made in this browser session. Refresh the live catalog and check for intervening changes before uploading.

## Full catalog checks

Ran l10n-lint on all 2,241 entries. It reported zero errors and 42 warnings, mostly punctuation and placeholder boundaries. Svlang reported 11 anglicism candidates, including variable names and the accepted Swedish verb “mejla”. Its writing-rules pass reported no issues. Hunspell and full terminology and translation-memory matching also ran. The resulting matches are review candidates, not verified errors. A targeted manual comparison covered the flagged entries and 43 longer strings containing restriction or sequencing terms. Browser upload remains unverified. The consent tab is no longer present in the browser session.

## Manual privacy and permissions pass

Compared 61 longer privacy, permission and account-related strings with the English. Corrected a missing relative pronoun in the two-factor authentication explanation and improved word order in two login-link messages. Also reviewed 43 other long strings. The current complete PO includes these changes. Automated checks were rerun after the edits, with zero lint errors and 42 warnings. The remaining shorter interface strings have not all been manually reviewed.

## Interface pass

Compared all 225 entries with English source lengths from 65 to 125 characters. Made six wording or formatting corrections, including the other-session logout message, YubiKey code instructions and the acting-on-behalf indicator. The changes are recorded in interface-corrections.json. Full-file validation was rerun and still reports zero lint errors and 42 warnings. Shorter entries remain to be reviewed.

## Short interface pass

Compared 448 entries with source lengths of 25–44 characters and made 12 corrections. Source inspection clarified the reviewer filter, project-form approval, SOW, and account impersonation messages. Changes are recorded in short-interface-corrections.json. Full-file checks were rerun with zero lint errors and 42 warnings. The 1,272 shorter entries and nine plural entries remain to be reviewed.
