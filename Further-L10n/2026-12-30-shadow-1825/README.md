# Shadow – granskning av PR 1825

PR 1825 var sammanslagen den 29 december 2026. UID- och GID-platshållarna stämmer med källkoden. Två extra radbrytningar återstod i de svenska meddelandena. De har tagits bort i uppföljnings-PR https://github.com/shadow-maint/shadow/pull/1872 . Uppföljningen är öppen och väntar på granskning. Kontrollerad 2026-12-30. Alla kontroller för PR 1825 passerade.

Kontrollerna omfattade manuell jämförelse med newuidmap och newgidmap, msgfmt, git diff --check, l10n-lint, svlang och hunspell med sv_SE. Stavningsverktyget markerar tekniska UID/GID-beteckningar. TM- och termträffar behöver bedömas i sammanhanget.
