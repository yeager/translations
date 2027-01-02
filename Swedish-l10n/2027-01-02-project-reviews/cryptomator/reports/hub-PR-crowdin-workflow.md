## Swedish locale registration

Register sv-SE for message loading, locale detection, date and number formats, and the language selector. Add the English language name and clarify the projected seat-limit warning following #515.

## Translation workflow

Swedish translations are maintained through Crowdin. The Swedish JSON changes have been removed from this PR to preserve the one-way synchronization workflow. The reviewed catalogue remains available locally. Crowdin currently has 693 Hub source strings. Two clearer existing Swedish proposals for the emergency-access status and scenario labels were voted for. Selection and approval remain with the project. The new `locale.sv-SE` source key will also need its Swedish translation once synchronized.

## Validation

- The actual i18n module was transpiled and run with TypeScript 6.0.3 and Vue i18n 11.4.24.
- Swedish browser locale detection, existing locale mappings, date and number formatting, and an existing Swedish message were verified in isolation.
- The regression test now checks an existing Swedish message, so it does not depend on the new Crowdin key having synchronized.
- `git diff --check` and Gitleaks passed. Full frontend typechecking, build and authenticated UI smoke tests were not run.

AI assistance was used to prepare and review this contribution.
