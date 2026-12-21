# Review exceptions — LinuxCNC batch 3210

- `10 DPM`, `10 Ipm`, `REL`, `ABS`, `MV:100 %`, axis letters, and format strings are machine display values/units, so they remain technical.
- `backups` is the literal folder name shown in the pncconf warning.
- LinuxCNC, HAL, MDI, HALui, Classicladder, Halmeter, Halscope, PNCconf, PyVCP, G53, G92, MODBUS, mesaflash, and `halrun -U` are product, protocol, UI, or command identifiers.
- `test2` is a sample gscreen button label; it is rendered as `Test 2`.
- The source `Set to ..` opens the `setpValue` entry dialog in halshow. `Ange värde…` is the contextual Swedish label; l10n-lint reports two punctuation warnings because the source uses two dots.
- One `Zero Origin` source unit starts with a literal space; its translation preserves that space even though l10n-lint notes a consistency difference from the same label without the space. `Tool#` is naturally translated as `Verktygsnr`; l10n-lint flags only the boundary difference.
- Hunspell exceptions in this batch are proper names, identifiers, standard abbreviations, and technical compounds (for example `sserial`, `pulsgivarskala`, `referenskörning`, and `stegmotormaskiner`). No spelling error remains.
