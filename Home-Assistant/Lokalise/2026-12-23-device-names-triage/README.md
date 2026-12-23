# HA Core device-name warning triage and fresh MA status

Date: 2026-12-23. HA Core source remains `454105a479c32624746b2b963a4a0a572799637b`; MA frontend/server/mobile source commits also match the previous checked revisions.

## HA Core

The current stored full-catalog l10n-lint report contains 24 `max-length-ratio` warnings. These are review prompts, not evidence that a translation is wrong. The long translations generally identify the full device/entity function where the English source uses a short technical label. Context was checked for several candidates:

- APCUPSD `min_time`: the code maps this to `mintimel`; APCUPSD defines this as the minimum battery runtime threshold for system shutdown. “Minsta återstående batteritid vid avstängning” expresses that threshold.
- Roborock `off_peak_end`: the code maps it to the valley electricity timer end, so the Swedish charging/low-price interval context is appropriate.
- WHOIS `client_hold` and `server_hold`: the translations distinguish registrar and registry DNS-delegation holds.
- Teslemetry `aborted_valet_mode`: aligned the “Valet Mode” term with the same integration’s service wording, changing the target to “Avbröts eftersom parkeringsserviceläget var aktiverat”. Current API readback is verified in the attached JSON. Targeted l10n-lint reports 0 errors/0 warnings; svlang writing/consistency are clean, naturalness 10/10, and Hunspell-sv found no unknown words.

Other short-label warnings remain candidates where the exact displayed context is not available from generic HA strings. No bulk edits were made.

## Fresh Music Assistant Lokalise status

A new API audit found zero empty, fuzzy, or unverified active Swedish targets in frontend (3,436), mobile (774), server (3,438), and desktop (180). The machine-readable status is attached.
