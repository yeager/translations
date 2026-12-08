# LocalSend – svensk lokalisering (2026-12-08)

Tre saknade svenska strängar lades till i `app/assets/i18n/sv.json` på `yeager/localsend`:

- `settingsTab.general.alwaysOnTop`: `Alltid överst`
- `settingsTab.general.alwaysOnTopUnavailable`: `Stöds inte i Wayland`
- `dialogs.favoriteEditDialog.invalidPort`: `Ange ett heltal mellan 1 och 65 535.`

Ändringen bygger på den granskade grenen `sv-missing-ui-20261113`. Grenens innehåll låg i `_missing_translations_sv.json`; strängarna integrerades i den riktiga svenska katalogen och grenen gjordes till förälder i en manuellt upplöst merge-commit. GitHub-compare bekräftade efteråt `ahead_by=0`.

Katalogkopia: [`sv.json`](./sv.json)
