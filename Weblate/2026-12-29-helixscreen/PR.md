## Swedish localization

Adds `translations/sv.yml` and the generated runtime XML pack for Swedish. The catalog matches the current English keys and preserves format placeholders.

## Language activation

Following the translation contributor guide, please register Swedish (`sv`, displayed as **Svenska**) in the language settings and first-run chooser when reviewing this contribution. Please also confirm Swedish one/other plural handling and any locale formatting defaults.

## Validation

- YAML shape check passed
- Project format-specifier check passed
- Runtime translation generation passed
- All 7,710 English keys have a Swedish value

The translation was prepared with tooling and reviewed locally. Printer-specific terminology and UI fit would benefit from an additional in-app review. I have not run a full application build or tested on a physical printer.

PR https://github.com/prestonbrown/helixscreen/pull/2480
Commit 8e8e43a15a. Swedish activation requested from maintainers. Weblate language creation is disabled for this component. Automated checks passed for YAML shape and project format specifiers. Full app build and physical printer testing were not performed. Translation tooling and targeted review do not guarantee semantic accuracy.
