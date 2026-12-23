# HA Core and Music Assistant live rescan

## Home Assistant Core

The active Lokalise API inventory returned 81,178 keys, 5 fuzzy/unverified entries, and 25 entries with empty Swedish targets. The 25 empty entries were individually compared with their English API value and the current Home Assistant Core source at `a36d4bdb5db9c5d3130114b85d53c4310f5d300d`. None has a nonempty direct source-text leaf: they are empty JSON/container entries, removed paths, or empty descriptions whose corresponding direct source path does not exist. They were skipped rather than filled speculatively.

The five fuzzy/unverified entries are four System Monitor legacy paths absent from the current `strings.json`, plus `component::homeassistant::options::step`, whose English and Swedish values are both empty plural JSON. The verified ENGIE entry is no longer flagged. No further source-backed translation was appropriate in this set.

## Music Assistant

A fresh API inventory at the timestamp in `ma-live-status.json` covers active frontend, mobile, server, and desktop keys. All have zero empty, fuzzy, or unverified Swedish values. Lokalise reports every entry as manually unreviewed; that metadata is reported, not counted as individual review.

Frontend and server source comparisons at the timestamp in `ma-source-comparison.json` found no missing or extra keys and no English source drift. There are 28 frontend and 40 server Swedish values differing from the checked-in source snapshots, mostly keys absent from those snapshots; differences alone are not translation defects.

## Scope

This is an inventory and source-presence audit. It does not claim that every HA or MA Swedish string has received a new manual linguistic review. All direct changes from this work period have separate review records.
