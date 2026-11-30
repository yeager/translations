# Home Assistant Core review batch 0200

- Date: 2026-11-30
- Lokalise positions: 24,518–24,637 (120 strings)
- Source revision: `45570187c1096169efe67aad1dcf0890aef6f935`
- Coverage: 83 direct source matches, 20 reference edges (19 distinct owners; all 20 English and Swedish values match live), and 17 historic entries whose old source paths are absent. All 17 had prior report traces. Two old Ollama paths were matched to and reviewed against their current config-subentry equivalents; 15 remain traceable historic follow-ups without direct current equivalents.
- Outcome: 31 corrected values were saved and confirmed by API readback: 26 current-block strings, the two historic Ollama values and three out-of-block live owners. The owner changes cover Habitica's “Dailies” label and Ollama's current model-memory duration fields; the corresponding references and old Ollama entries now agree.
- QA: 0 empty targets, 0 plural rows and 0 placeholder mismatches. `svlang` style and punctuation checks passed; no anglicisms found. Hunspell flagged only placeholders, code fields and numeric literals.
- Reviewed-status flags were not changed because the Lokalise account lacks review permission, as reported by the user.
- TMX: 63,326 translation units; SHA-256 `7168eba5facfa26a7f46751c197b8b417a00b6baf87270cd22457d78bb80278e`. It includes 123 batch and retroactive manifest records.
- Next position: 24,638. Remaining: 53,217 of 77,854 indexed keys.
