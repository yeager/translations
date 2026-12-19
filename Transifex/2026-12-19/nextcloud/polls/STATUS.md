# Nextcloud Polls: Swedish row review

- Resource: `o:nextcloud:p:nextcloud:r:polls`
- Current live snapshot: 791 strings; all 791 have non-empty Swedish translations.
- Review coverage: rows 1–100 individually reviewed with recorded decisions; 691 remain.
- Corrections: 29 unique translation units corrected and API-readback verified (16 in batch 1, 13 in batch 2). Batch 2 generated 14 write requests because one wording refinement was resubmitted; its final value was read back for all 50 rows.
- API readback: all 50 rows in batch 2 match the final reviewed targets. No reviewer/proofreader flag changed; the account has the Swedish `translator` role.
- TMX: all 100 reviewed source strings are present in the single Nextcloud TMX; 101 form-level units total because one earlier source has two plural forms.
- QA, batch 2: `msgfmt --check` passes; `l10n-lint` 0 errors/0 warnings; `svlang` writing rules, anglicism and consistency checks pass; per-row naturalness average 10.0/10 with no findings; Hunspell flags only technical placeholders (`{actor}`, `{newOwner}`, `{optionTitle}`, `{pollTitle}`); placeholder and terminal-punctuation checks have 0 mismatches.
- `swedish-foss-terminology` supports `Poll` → `Omröstning`, `Polls` → `Omröstningar`, `Option` → `Alternativ`, `Owner` → `Ägare`, `Comment` → `Kommentar`, `Confirmation` → `Bekräftelse` and `Access denied` → `Åtkomst nekad`.
- No resource-specific stable-ID evidence existed for rows 51–100 in the canonical Nextcloud TMX before review.

Batch decisions and API receipts are in `review-batch-0001.json` and `review-batch-0002.json`; latest full live snapshot is `joined-live-after-0002.json`. The audit remains active.
