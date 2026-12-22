# Home Assistant reference audit and corrections — 2026-12-22

## Source and live data
- Home Assistant Core upstream commit: `309427cac005fdc31d489d164a5e8dabadc5c523` (2026-12-22).
- Current Lokalise Core project key count: 81,178.
- Source scan found 20,420 reference edges. Seventeen referenced names are not present in the current Lokalise key list and were skipped.
- Compared live Swedish translations for all references with available key details. Twenty edges had Swedish values that differed from their source owner.

## Changes submitted to Lokalise
All 20 mismatched aliases were updated using the direct reference from the current HA source. Live readbacks confirmed that all 20 now resolve to the same Swedish value as the owner.

Three owner translations were corrected to break stale reference chains or preserve a source placeholder:
- Z-Wave `set_value` entity description: `ID:n för de entiteter som åtgärden ska riktas mot.` The older Swedish owner value pointed back to `invoke_cc_api`, forming a cycle with the current source references. Seven aliases now resolve to this owner.
- TTS `speak` media player description: `Mediaspelare som meddelandet ska spelas upp på.` Its old Swedish value pointed back to the `say` alias; both aliases now resolve.
- Sonos `subscriptions_failed` title: `Nätverksfel: prenumerationerna misslyckades för {speaker_name}`. Restored the source placeholder before updating the alias reference.

Other corrected alias groups: Tomorrow.io health state, two Template temperature descriptions, two SwitchBot Cloud light effects and six Bayesian observation titles.

## QA
- `l10n-lint`: no issues in the reviewed PO sample.
- `svlang skrivregler` and `svlang svengelska`: no findings on final Swedish text.
- Hunspell Swedish expanded dictionary: no misspelling flags on final text.
- Swedish TM exact matches confirmed for the TTS description, Tomorrow.io state and Bayesian title. Existing HA TM also contained an earlier Z-Wave rendering; the final wording was adjusted to pass Hunspell while preserving the same meaning.
- Read-only API calls briefly received HTTP 429; the same readbacks succeeded after honoring the retry delay. The API rejected setting review status with “No permission to update translation status”, so only translation values were submitted; existing review flags were left as Lokalise controls them.

No PR or branch was created.