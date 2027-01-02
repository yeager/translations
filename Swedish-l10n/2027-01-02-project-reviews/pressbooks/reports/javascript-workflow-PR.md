Pressbooks' JavaScript gettext messages need JSON catalogs, but the Crowdin download workflow currently commits only MO files. It also compiles from the initial base-branch checkout rather than explicitly checking out the PO files on the Crowdin PR branch.

This change checks out the Crowdin PR's exact head SHA, compiles MO and per-script JSON catalogs, and commits both resource types to that branch. JSON generation uses temporary PO copies so older WP-CLI versions cannot strip JavaScript messages from the original PO files. A head-SHA check rejects a branch that changed during compilation; the branch update remains non-forced. With no open Crowdin PR, compilation and the commit step are skipped.

Validation:
- Parsed the workflow YAML and ran its exact compilation shell step locally using WP-CLI 3.0.1 against the reviewed Swedish Pressbooks PO.
- Confirmed the source PO remained byte-for-byte unchanged. All PHP MO translations matched the reviewed catalog; the 14 JavaScript messages were emitted into four JSON files (source and built paths).
- Executed the actual github-script snippets with API fixtures for a successful MO + four-JSON commit, changed-head rejection, and no open PR.
- Loaded those JSON files through WordPress 6.9's actual WP_Scripts translation loader and evaluated its generated code with the actual wp.i18n bundle: all 28 source/built-path lookups matched the 14 reviewed Swedish messages; English locale fallback was also checked.

GitHub Actions has not been run live for this change. Plugin code must also register script translations; a companion Pressbooks PR will supply that part.

Prepared with OpenAI Codex assistance.
