# Home Assistant Core review batch 0198

- Date: 2026-11-30
- Lokalise positions: 24,278–24,397 (120 strings)
- Source revision: `45570187c1096169efe67aad1dcf0890aef6f935`
- Coverage: 92 direct source matches, 25 reference edges (23 distinct owners; all live English and Swedish values match), and 3 historic entries with removed source paths. Eight entries in the block had prior report traces; those traces were checked.
- Outcome: 39 corrected target values were verified with live API readback. Some were already current after a partial save or a corresponding update. Corrections include Roborock map and status labels and the Statistics selector, checked against `statistics/sensor.py`.
- QA: 0 empty targets, 0 plural rows, 0 placeholder mismatches. `svlang` writing rules and anglicism checks passed. Hunspell found no remaining words in the proposal text.
- Lokalise review flags were left unchanged because the account lacks review permission, as reported by the user.
- Historic follow-ups: Roborock's removed duplicate battery error, AirGradient's old one-day calibration option and BMW ConnectedDrive's removed China region entry remain traceable; their translations were already correct.
- TMX: 63,089 translation units; SHA-256 `362b70fe3bc55a0b74f8f906240244249a0e9fac4d99c5b454b6c288f0199a1f`.
- Next position: 24,398. Remaining: 53,457 of 77,854 indexed keys.
