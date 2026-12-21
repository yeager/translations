# Review exceptions — LinuxCNC batch 3690–3876

- `gstreamer0.10-plugins-base` and `libvte-2.91-0` are exact package names in diagnostic messages; their `plugins` text and hyphenated version are kept intact. l10n-lint reports warnings for these technical identifiers only.
- `DM860T`, `TB6600`, `Smart Serial`, `Pi`, RTAI, LinuxCNC, HAL, Mesa, ClassicLadder, Gscreen, G-code/M-code, NURBS, Modbus, `G10`, `M%d`, `G53`, `G92`, `%s`, `%d`, `%f`, `%(name)s`, and `{}` are names, codes, values, or format fields and remain technically exact.
- The dynamic Touch Off label keeps its executable conditional and variable identifiers; its displayed wording is localized.
- Existing hunspell flags are product names, package names, source identifiers, standard abbreviations, and reviewed Swedish technical compounds. `svlang` reports no hits.
- Whitespace-only glade strings are retained byte-for-byte as layout data.
