# Shadow PR 1825

PR #1825 är sammanslagen och godkänd. Kontroll av aktuell master visar rätt UID/GID och antal i båda användningsmeddelandena. Sammanslagningsversionen hade dubbla radbrytningar som har rättats på master. Ingen ny ändring behövs.

Kontroller av aktuell master omfattade msgfmt för hela katalogen samt l10n-lint, svlang och hunspell för de två meddelandena. UID/GID och platshållare ger väntade stavningsmarkeringar. Manuell jämförelse mot engelskan bekräftade argumentordningen.
