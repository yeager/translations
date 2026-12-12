# qBittorrent Swedish review — 2026-12-12

Reviewed current `qbittorrent_master` and `qbittorrent_webui` rows against the manually reviewed 5.3 catalogue. Matching required the same client/WebUI family, source text, context, comment, and plural status.

- 4,013 current rows reconciled: 3,033 exact target matches and 947 target differences against the reviewed 5.3 reference; 33 current rows had no 5.3 match.
- 29 reviewed 5.3 rows no longer present upstream are retained in the PO/TMX memory.
- 244 target updates were accepted by Transifex and confirmed by API readback.
- 714 proposed target changes remain pending because Transifex returned 403 for rows already marked reviewed. They are clearly recorded in the JSON/TMX; no review permissions were bypassed.
- `msgfmt --check` passed for all 4,042 retained/current PO entries.
- `l10n-lint` reported no remaining errors when its printf-placeholder check was disabled. The check misreads Qt placeholders such as `%1s` and `%1d`; a separate Qt `%N` placeholder comparison passed. The remaining 32 warnings include punctuation and casing heuristics that require contextual review.
- `svlang check` found no anglicisms and rated naturalness 9.2/10. It flagged the standard Swedish verb “prioritera” as a naturalness suggestion and `ffff`/`xxx` in literal technical strings; these were checked in context.
- Hunspell review of the 33 new rows flagged only qBittorrent, file-name examples, and the productive compound `torrentmetadata`.

The TMX contains the proposed reviewed target for each row and a property identifying whether it is already live, was saved and read back, or is pending reviewer permission.
