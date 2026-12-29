# Arch OS – svensk lokalisering

System Manager och Installer översattes lokalt från Weblates PO-kataloger. Källnycklarna jämfördes med projektens aktuella POT-filer vid upstream-commits a4d0570 och fc1fd74. Språknamnet är Svenska, vilket Rust-koden använder som språkets eget namn.

Alla 727 poster har publicerats och återlästs. System Manager hade 479 exakta träffar. Installer hade 248 översatta poster, varav en befintlig text (Filter → Filtrera) bevarades vid kompletteringen. De 213 återstående posterna i kompletteringen matchade vid återläsning. Se recovery-readback.json och installer-resume-readback.json. De faktiska publicerade katalogerna finns i system-manager-live-recovery.po och installer-after-resume.po.

msgfmt passerade för båda lokala katalogerna. l10n-lint gav 0 fel och 5 varningar för System Manager, främst identiska svenska pluralformer, och 0 fel och 0 varningar för Installer. svlang, hunspell-sv, swedish-tm och swedish-foss-terminology användes som stöd. Platshållare och radbrytningar jämfördes mot källan. Rust-byggtest kördes inte eftersom cargo saknas i miljön. Gränssnittet har inte körts.
