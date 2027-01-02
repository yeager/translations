# Legacy 004 held drafts corrected

Ten exact old `needs_check` revisions were corrected: five substantive or clarity findings from Malin's independent review (clamdscan, apt-listbugs, libharfbuzz-dev, libqt6statemachine6 and libcolord-gtk4-1t64), plus five capitalization warnings. The original LSP plugin name remains held separately because the forbidden-term warning can be a false positive for that proper name; this batch does not bypass it.

Revision v3 has 10/10 current five-tool QA reports, zero lint errors and zero warnings. The current signed English, source and candidate hashes, format and advisory triage were verified. The author compared each corrected source/candidate; Malin independently found all ten v3 texts equivalent.

For each predecessor, guarded local replacement checked the exact old batch/QA and independent finding, or the exact old warning hold, plus unlive status and item/evidence. A SQLite transaction superseded the old revisions and inserted ten new `qa_pending` rows. The normal bound import advanced all ten to `assistant_compared`. Two local passes are recorded and `independent_account_review=False`. No DDTSS submission, account vote, or publication is asserted.
