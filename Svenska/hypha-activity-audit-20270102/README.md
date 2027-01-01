# Hypha activity label source comparison

Compared 69 Swedish activity labels with the English strings in
hypha/apply/activity/options.py. The comparison identified tense and wording
changes submitted in the associated Hypha reviews. The reviewed PO reflects
the snapshot before the final unarchive-label correction.

Msgfmt and l10n-lint passed on the extracted labels. Svlang, Hunspell,
Swedish terminology and translation memory were run. Hunspell flagged
“avarkiverade”, which was subsequently replaced with a clearer phrase.
