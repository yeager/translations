# Home Assistant Core source-path follow-ups — batch 0311

## `component::alexa_devices::config::error::wrong_country`

Lokalise retains the English source “Wrong country selected. Please select the country where your Amazon account is registered.” and Swedish target “Fel land har valts. Vänligen välj det land där ditt Amazon-konto är registrerat.” The current `alexa_devices/strings.json` has no `config.error.wrong_country` key, and current `config_flow.py` contains no matching country-selection error. No current source owner exists to validate a remapping. Keep the entry visible as a historical item until its consuming runtime path is identified.

## `component::opower::config::step::mfa::data_description::totp_secret`

The current Opower flow collects TOTP secrets in `config.step.credentials` and reuses that description during reauthentication. The old `config.step.mfa` key is absent. Its candidate current owner, `component::opower::config::step::credentials::data_description::totp_secret`, now explicitly says the value is not a six-digit code and is around 16 characters. The old Lokalise entry was updated to include those instructions and mapped to the current source, but retain the legacy path relationship for traceability.

Neither item was skipped; the path difference is recorded separately from live-source translation matches.
