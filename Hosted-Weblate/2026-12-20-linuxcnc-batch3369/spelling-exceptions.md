# Review exceptions — LinuxCNC batch 3369–3529

- `Center Tab Embedded` and `Rightside Embedded` are layout choices in the pncconf panel, so both were localized as placement descriptions. The right-side option was corrected from the previous batch after inspecting `vcp.glade`.
- `Center Tab Embedded` is rendered as “Inbäddad flik i mitten”; `Rightside Embedded` as “Inbäddad till höger”.
- `BASE_PERIOD`, `MAX_VELOCITY`, `MAX_ACCELERATION`, `STEPGEN_MAXACCEL`, `BACKLASH`, `G10`, `M%d`, `G53`, `G92`, `%s`, `{}`, RTAI, HAL, MPG, G-code/M-code, board models, protocol values, CLI flags, and file names are technical identifiers or values. They are intentionally retained.
- Literal percent examples in HAL comments are localized with Swedish spacing (`25 %`, `100 %`). The local format checker has a targeted exception because the source's `% larger` is misread as a printf placeholder; it verifies the literal percent count instead.
- `Center Tab Embedded`/hardware and board names, command names, and technical compounds in the hunspell output were reviewed as identifiers or valid Swedish compounds. No spelling errors remain.
- Source `Set to ..` is contextualized as `Ange värde…` based on the `setpValue` handler. Previous batch note contains the corresponding punctuation warning.
- `Add as Pin(s)`, `Add as Signal(s)`, and `Add as Param(s)` use Swedish plural labels; the source's optional `(s)` notation is not retained literally.
