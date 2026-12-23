# Home Assistant — Teslemetry Powerwall pairing error

## Lokalise change

Project: Home Assistant Core (`130246255a974bd3b5e8a1.51616605`)

Key: `component::teslemetry::exceptions::energy_site_not_paired::message` (key ID `987003127`, translation ID `10437523703`)

English source:

> Teslemetry is not paired with the Powerwall system for {site}, pair it in the Teslemetry console, or set up local control if its Powerwall gateway runs firmware older than 27.2

Verified Swedish:

> Teslemetry är inte parkopplad med Powerwall-systemet för {site}. Parkoppla systemet i Teslemetry-konsolen eller konfigurera lokal styrning om Powerwall-gatewayens fasta programvara är äldre än version 27.2

The previous target omitted the firmware condition, which is relevant to when local control is the available alternative. The current source also states this condition in the matching `energy_site_not_paired` fix flow. The placeholder `{site}` is preserved.

## Review tools

- `l10n-lint`: one entry, no issues.
- `svlang skrivregler`: clean.
- `svlang consistency`: consistent.
- `svlang svengelska`: no anglicisms.
- `svlang natural`: 10.0/10.
- Expanded Swedish Hunspell dictionary: no unknown words after excluding `{site}`.
- `msgfmt --check`: no format errors; only missing optional metadata in the temporary one-entry PO.
- Home Assistant Swedish TM: consulted for gateway/firmware phrasing. Existing HA strings vary between *firmware* and *fast programvara*.
- Swedish FOSS Terminology: the general `firmware` term maps to `fast programvara`; this is used here as `fast programvara` in the gateway context.
- Lokalise API write/readback: exact target confirmed, `is_unverified=false`, `is_fuzzy=false`.
