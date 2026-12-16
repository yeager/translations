# Retroactive localization review archive

This archive contains 12,280 reviewed Swedish localization outputs, deltas, and validation/status reports preserved from local backups. Repeated full Blender catalog snapshots are omitted where delta outputs exist. Two files flagged by gitleaks were excluded; see `excluded-by-secret-scan.json`.

To restore the payload, concatenate `reviews.tar.zst.part000` through the final numbered part in order, then run `zstd -d reviews.tar.zst` and extract the tar. The compressed manifest is `manifest.json.zst`; it lists SHA-256 checksums for every archived file.

Generated 2026-12-16 for `yeager/translations`.
