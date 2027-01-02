The accessibility and color-picker scripts use wp.i18n.__ with the pressbooks domain, but their script handles never register that domain or the plugin's translation directory. Consequently their 14 messages remain English even when the PO translations exist.

Register script translations immediately after enqueueing pb-a11y and at all three color-picker enqueue sites: catalog, theme options, and cover generator. WordPress adds the wp-i18n dependency when registering translations. Extend the existing WordPress tests to check the domain, translations path, and color-picker dependency on those pages.

The corresponding JSON-generation change is https://github.com/pressbooks/reusable-workflows/pull/80. Both parts are needed for translated JavaScript messages; this PR does not include generated locale files, which should continue to come from Crowdin.

Validation:
- PHP syntax checks passed for all four changed files; git diff --check passed.
- Generated the Swedish per-script JSON catalogs using WP-CLI 3.0.1 from the fully reviewed PO, preserving its bytes.
- Used WordPress 6.9's actual WP_Scripts, load_script_textdomain and wp_set_script_translations code with isolated environment stubs. The exact registration statements from this change load the correct catalogs for both source and built asset paths.
- Evaluated the resulting inline translation code with WordPress's actual wp.i18n bundle: all 28 lookups across four JSON catalogs returned the expected 14 Swedish messages. An English locale correctly produced no Swedish catalog.

The full Pressbooks WordPress PHPUnit suite and browser UI have not been run locally. The added PHPUnit assertions are supplied for upstream CI.

Prepared with OpenAI Codex assistance.
