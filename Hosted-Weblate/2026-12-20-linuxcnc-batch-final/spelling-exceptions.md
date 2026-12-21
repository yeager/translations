# LinuxCNC batch spelling review

`hunspell-sv` reported the following 60 tokens. Manual review found no misspellings.

- Hardware/model identifiers and code values: `7i29`, `7i30`, `7i33`, `7i40`, `7i48`, `ENCA`, `ENCB`, `IDX`, `s32`, `float`, `COMMAND`.
- Project/UI and component names: `LinuxCNC`, `PNCconf`, `Gmoccapy`, `Qtdragon`, `QtPlasmaC`, `Classicladder`, `PyVCP`, `HALUI`, `THCAD`, `Touchy`, `Mesa`, `MDI`, `MPG`.
- Protocol and signal abbreviations: `PWM`, `PDM`, `UDM`, `MPG`; the fragments `PWM-` and `WM` occur because the source uses a GTK accelerator in `P_WM`.
- Reviewed Swedish technical compounds: `bågspänning`, `huvudsteggenerator`, `motor:ledskruv`, `pulsgivarpuls`, `resolversignal`, `servoaxel`, `stegstyrning`, `stegstyrsignal`, `stifttilldelning`, `tandemstegmotor`, `upptäcktsmetadata`, `stegealternativ`, `stegeprogram`, `nödstoppknapp`, and related inflections.
- `s.pncconf` and `pyVCP` are technical/file identifiers.

The full raw Hunspell output is saved in `spelling.txt`; spellings were checked against LinuxCNC terminology and source context.
