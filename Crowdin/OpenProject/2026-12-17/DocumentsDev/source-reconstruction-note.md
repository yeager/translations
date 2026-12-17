# Upstream Swedish file reconstruction note

The full upstream `sv.yml` was fetched once from the official OpenProject `dev` commit listed in `github-source-manifest.json`. While creating the reviewed full file, the fetched bytes were overwritten before a separate original copy was saved. To honor the once-per-day download limit, the upstream values were reconstructed from the saved pre-review Crowdin translation snapshot, the old text values in `reviewed-delta.json`, the pre-review file contents checked during review, and the previous plugin translation values in the stable release component snapshot.

`sv-upstream-reconstructed.yml` preserves the full YAML structure and translation values, but its serialization may differ from the downloaded original bytes. Its SHA-256 therefore does not match the upstream source manifest. The English source file `en.yml` is byte-for-byte the official `dev` file and was not modified.
