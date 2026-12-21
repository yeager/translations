# Review exceptions — LinuxCNC batch 3530–3689

- `Center Tab Embedded`/`Rightside Embedded` were previously corrected as panel placement labels after source review. `Smart Serial 6/7`, PNCconf, LinuxCNC, HAL, G-code/M-code, G10, M%d, G53, G92, Modbus, RTAI, Mesa, ClassicLadder, PyVCP, Gscreen, Stepconf, board names, firmware, and command/file identifiers are retained as technical names or values.
- `Continue? (y/n)` keeps the source keys: pncconf's CLI handler accepts only `y` or `Y`, so translating these letters would make the prompt unusable. This is the single l10n-lint terminology warning.
- The literal measurement values `0.001mm (0.00004")` remain unchanged in a generated HAL comment. `BASE_PERIOD`, `HOME_IGNORE_LIMITS`, `MAX_VELOCITY`, `MAX_ACCELERATION`, `STEPGEN_MAXACCEL`, `BACKLASH`, `--noprefs`, and other config tokens are kept intact.
- Numeric format directives and all control/accelerator markers were checked. Hunspell misses are proper names, hardware/API identifiers, source-code terms, abbreviations, and intentional Swedish technical compounds. `svlang` reports no hits.
- The UI labels `Add as Pin(s)`, `Add as Signal(s)`, and `Add as Param(s)` are expressed with Swedish plural labels; source parentheses are not meaningful in Swedish.
