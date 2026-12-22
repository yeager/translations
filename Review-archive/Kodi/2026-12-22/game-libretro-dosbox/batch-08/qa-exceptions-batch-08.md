# Intentional Kodi batch 08 QA exceptions

- The 45 `number-range-dash` warnings are option values, not prose. The source `resources/settings.xml` stores each horizontal/vertical trigger range verbatim (for example `300-310`) and the value must retain its ASCII hyphen.
- l10n-lint's informational numeric mismatch on `49.716kHz` is the Swedish decimal-comma display label `49,716 kHz`. The sampling rate remains 49 716 Hz.
- Weblate initially marked `#30897` failing because the translation equaled the source `Pinhack`. The descriptive Swedish label `Pinhack för flipperspel` was uploaded as a one-entry correction and read back with no failing check.
- `#30124` was already marked translated as `auto` but displayed unchanged. It is now `Automatiskt`; source settings use `#30124` as a visible option label while keeping runtime values in the option element.
