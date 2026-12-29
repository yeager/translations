# Debian DDTP Swedish review snapshot — 2026-12-29

This is a work-in-progress archive, not a claim of complete Swedish coverage or independent approval. The authoritative publication state is the Debian archive and DDTSS. Counts change as the archive and queues change.

## Contents

- `batches/` preserves candidate text and source text from historical owner batches. Historical filenames containing “reviewed” do not establish independent review.
- `qa/` contains available automated reports for those batches. Aggregate reports were included only when their batch SHA-256 matched. The tools include svlang, hunspell-sv, swedish-tm, l10n-lint and Swedish FOSS terminology. Warnings require interpretation and automated checks cannot establish semantic correctness.
- `corrections-and-drafts/` holds source/identifier corrections, available QA and correction receipts, and signed-paragraph advisory drafts. A draft is not a submission or an approval.
- `workbench/` holds local candidate proposals. `ubuntu-input/` holds imported Ubuntu candidates. Ubuntu translations are unreviewed inputs and must be matched to current Debian source and reviewed before use.
- `receipts/` contains selected non-session fields from submission, public-check and semantic-comparison journals. A saved DDTSS revision, a review receipt, and an exact public archive match are distinct states. Historical labels alone are insufficient evidence of independent approval.
- `source-index/` contains the Debian release metadata and translation indexes used for source comparison. Verify InRelease with the Debian archive keyring and verify index hashes against the signed release before relying on them.
- `tools-reference/` contains snapshots of relevant local scripts for reference. They depend on the surrounding local project and installed tools and are not a standalone distribution.
- `status/` contains available point-in-time reports. `manifest.sha256` records file hashes at export time.

## Review and publication

Use the current English description and preserve package identifiers, paragraph boundaries, placeholders and technical meaning. Run the available tools, inspect warnings and compare the Swedish against the source. Save only attributable actions. Independent approval requires actual independent reviewer actions; local automated checks and account names do not prove this. Verify the exact submitted revision and subsequently compare with the signed Debian archive. Hold mismatches and continue with other packages.

The project remains incomplete. Source indexes are a snapshot and cannot establish current live queue state. Local drafts and pending public checks must not be counted as fully published translations.

## References

- https://www.debian.org/international/l10n/ddtp#rules
- https://ddtp.debian.org/ddtss/index.cgi/sv
- https://popcon.debian.org/
