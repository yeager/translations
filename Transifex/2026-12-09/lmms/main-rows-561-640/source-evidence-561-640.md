# LMMS source evidence, rows 561–640

Transifex resource: `o:lmms:p:lmms:r:lmms`; Swedish language `l:sv`.

The live Transifex inventory was fetched on 2026-12-09. All 80 IDs, source strings and appearance positions match the prior complete 3,048-row inventory; source metadata identifies the exact upstream file and line in `main-rows-561-640-live.json`.

## Primary upstream source

- [LOMMControls.cpp](https://github.com/LMMS/lmms/blob/master/plugins/LOMM/LOMMControls.cpp): establishes the six above/below-threshold ratio controls, attack/release controls, `Range`, and `Lookahead` fields.
- [LOMMControlDialog.cpp](https://github.com/LMMS/lmms/blob/master/plugins/LOMM/LOMMControlDialog.cpp): tooltips define `Range` as maximum gain increase; above-threshold settings as downward-compression threshold/ratio; below-threshold settings as upward-compression threshold/ratio; and Lookahead as an enableable function with fixed latency.
- [Mallets.cpp](https://github.com/LMMS/lmms/blob/master/plugins/Stk/Mallets/Mallets.cpp) and [LMMS Mallets manual](https://docs.lmms.io/user-manual/instruments/mallets): establish that Pressure, Motion and Speed apply to bowed bar instruments; the current Swedish labels describe bowing.
- [Swedish audio manual terminology](https://www.fmicassets.com/Damroot/Original/10021/OM_AudioBox-iOne-iTwo_11112023_SV.pdf): uses *kompressionsförhållande* for compressor ratio.

## API mutations

Nine translations were corrected and fetched back exactly: rows 579–581, 585–587, 596, 604 and 605. Reviewer/proofreader flags were not set because this account lacks reviewer permission.
