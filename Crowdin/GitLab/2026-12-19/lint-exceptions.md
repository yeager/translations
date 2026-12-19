# Lint-undantag för GitLab-deltat

`l10n-lint` utan `--gtk` rapporterar 8 varningar och 0 fel. Samma fynd visas med GitLab-termer. De är granskade:

- 6 `space-before-punctuation` gäller GitLabs merge request-ID med `!%{iid}` eller emoji-shortcodes `:%{name}:`. Blanksteg och kolon ingår i teknisk syntax och bevaras enligt källan.
- 2 `same-plurals` gäller oböjliga svenska substantiv: `arkiv` (singular/plural) och `fynd` i formuleringen `Ytterligare %{count} fynd visas inte.`
