# LinuxCNC Swedish review: final incomplete-unit batch

- Scope: all 142 currently untranslated and 17 fuzzy units (159 total) in `linuxcnc/linuxcnc` Swedish.
- Context: Stepconf, PNCconf, PyVCP, Mesa, axis setup, spindle settings and Touchy validation messages. Current source snippets are saved under `source-context/`.
- TM: exact-match suggestions from the local Swedish translation memory were inspected individually and compared with current source context; no uncertain suggestion was accepted automatically. The `t_o` range label is translated as “till” based on its placement between minimum and maximum axis values.
- Format: source placeholders, newlines, markup, boundary spaces and accelerator counts preserved. Display strings retain units, product identifiers and values. Accelerator collision comparison across changed entries found no duplicates.
- Terminology: `pulsgivare`, `referenskörning`, `PWM`, `PDM`, `HAL` and axis/stepper terms reviewed against source and TBX candidates.
- Local checks: `msgfmt --check --check-format`, `l10n-lint` (without `--gtk`), Hunspell Swedish, `svlang` and TBX exact-source candidate comparison. Details and outputs are in the adjacent JSON/log files.
