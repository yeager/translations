# Immich Swedish review

Reviewed the Swedish `immich` component and its glossary in Hosted Weblate on 2026-12-22.

## Final status

- Main component: 2,459 of 2,459 strings translated; 0 empty, 0 fuzzy, 0 failing checks.
- Glossary: 12 of 12 entries translated; 0 empty, 0 fuzzy, 0 failing checks.
- 472 distinct unit IDs have correction readbacks recorded in the JSON audit files.
- Reviewed strings were saved in Weblate. All remaining `has:check` results were inspected and dismissed where Weblate's reuse check flagged valid translations used for distinct source wording. The current live search returned no strings.
- `approved` is 0 for both components. This records Weblate's separate approval state; this review did not use an approval action.

## Validation and notes

The final PO exports pass `msgfmt --check`. Swedish lint and language-tool outputs are retained alongside the exports. The remaining tool findings are documented by their raw diagnostic files; these include project terminology, placeholders/examples, and checks that cannot infer context. They were reviewed against the source rather than blindly applied.

`fetch.py` and `build-final-snapshot.py` reproduce the exported PO files and stats from the saved API snapshot. The audit JSON files contain API readbacks for submitted corrections.
