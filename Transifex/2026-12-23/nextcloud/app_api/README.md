# Nextcloud AppAPI live update review

Compared all 320 live rows with the prior 318-row line review. Two IDs are new and 38 existing entries had changed. All 40 were re-reviewed; 22 translations were corrected and saved through the Transifex API with exact readback. The remaining 18 were accepted. Corrections include several clearly mismatched field labels (daemon connection, deploy daemon, expose type, load balancer IP, computation device and additional options), the ExApp restart policy label, and the two new HaRP version messages.

QA: msgfmt and l10n-lint pass; the Swedish writing-rule and punctuation check passes. Hunspell flags only technical identifiers and literal source placeholders.
