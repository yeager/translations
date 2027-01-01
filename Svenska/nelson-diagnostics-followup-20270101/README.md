# Nelson – Swedish diagnostics

Six diagnostic translations were reviewed and corrected in the local draft. The changes distinguish a vector with three elements from a three-dimensional vector, fix scalar-or-empty phrasing and preserve the system function name. Two warning messages now use a more natural ordinal construction. The final change distinguishes arrays from matrices.

The complete 2,521-key Swedish draft is in sv-refined.json. The original workspace contains the source, reference code and other generation inputs. reviewed-diagnostics.json records the changes and refine.py applies them. All catalog format tokens matched. Full-catalog l10n-lint reported 0 errors and 154 warnings.

Gettext, l10n-lint, svlang, Hunspell Swedish, Swedish terminology and translation-memory checks were run on the six changes. The draft remains local. Swedish language creation was previously denied by Weblate, and the rest of the draft has not received a complete semantic review.
