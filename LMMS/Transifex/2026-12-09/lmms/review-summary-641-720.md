# LMMS Transifex review, rows 641–720

Manually reviewed all 80 strings in resource `o:lmms:p:lmms:r:lmms`. Corrected 27 translations and saved them through the Transifex API; all 27 were checked against the pre-review value and read back with exact matches. The API account can edit translations but cannot mark them reviewed/proofread.

Corrections include MIDI import guidance, MIDI controller labels, instrument preset names, mixer Master → Huvudkanal, and Monstro oscillator labels (detune, stereo phase offset, and sync). Source code for Mallets, MIDI import/ports, Mixer and Monstro was reviewed.

Terminology findings: several global termbank entries were wrong or insufficiently contextual, including `Master` → `Säkerhetsansvarig`, `Reso` → `Uppl.`, MIDI velocity rendered as velocitet, MIDI controller entries rendered as regulator/kontroller, and oscillator detune/phase/sync labels. Context-specific updates are recorded in the accompanying LMMS terminology review.

QA: `msgfmt --check` passed; `l10n-lint` reported no errors or warnings; `svlang` found no anglicisms or style-rule issues; Hunspell candidates were inspected (remaining unknowns are technical names/abbreviations and one compound).
