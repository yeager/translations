# EasyEffects Swedish label correction

The live Swedish translation of “Your emails” contained an unrelated email address. It now reads “Dina e-postadresser”. The full PO was submitted and the corrected value verified in a fresh Weblate export.

Msgfmt and focused l10n-lint passed. Svlang, Hunspell, Swedish FOSS terminology and Swedish TM ran on the changed label.

A broader review of action wording in the 932-entry catalog found no confirmed reversed controls in the sampled matches. Full-catalog lint reported 0 errors and 16 warnings, including punctuation and technical notation. These checks do not establish full semantic equivalence.
