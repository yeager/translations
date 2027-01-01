# EasyEffects – Swedish audio controls

Compared the live Swedish UI strings with the QML controls and the upstream limiter documentation.

“Threshold boost” enables gain compensation so that a signal limited at the threshold reaches 0 dB. The Swedish action now reads “Kompensera för tröskelvärdet”. “Record threshold” in the subjective listening test now reads “Registrera tröskelvärdet”, matching the other threshold controls.

Both corrections were uploaded in the full PO and verified by downloading the live file. The focused entries were checked with msgfmt, l10n-lint, svlang, hunspell-sv, Swedish FOSS terminology and Swedish TM. Qt placeholder counts matched in the 932-entry snapshot.
