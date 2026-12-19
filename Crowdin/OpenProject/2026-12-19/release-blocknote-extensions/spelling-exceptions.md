# Stavningsundantag — OpenProject BlockNote-extensions

- `%{...}` is not used here; the runtime placeholders are `{{id}}`, `{{attribute}}`, and `{{value}}`. Hunspell flags the English variable names `attribute` and `value` inside these placeholders. They must remain unchanged because the program substitutes them.
- The full TypeScript scan includes English fallback text in hidden duplicate strings that are not editable in this Crowdin component. Hunspell findings in those inherited fallbacks are not Swedish spelling errors in the six reviewed translations.
- Hunspell accepts all visible Swedish target text, including `bindestreck`.
