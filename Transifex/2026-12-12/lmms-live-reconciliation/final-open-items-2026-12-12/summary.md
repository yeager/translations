# LMMS final live re-review — 2026-12-12

Reviewed all seven remaining differences against live Transifex content and context.

- Orders 12 and 15 were improved via API and read back exactly:
  - “Current language not translated (or native English).” → “Det valda språket är inte översatt eller har engelska som originalspråk.”
  - “Dummy (no sound output)” → “Dummy (ingen ljudutmatning)”
- Order 3044, “Resonance center frequency:” → “Resonansens mittfrekvens:”, was reviewed and retained.
- Order 7’s `?lang=sv_SE` URL was reviewed and retained.
- Three already-reviewed entries need corrections: order 3 should restore the source period, order 8 should use “Upphovspersoner”, and order 10 should say “Bidragsgivare sorterade efter antal incheckningar:”. Transifex returned HTTP 403 for the PATCH on order 3 because the translation is already reviewed; the same restriction applies to these reviewed rows. They remain in the queue for a user with reviewer/edit permission.
- The reconciliation queue now contains four target drifts: those three locked corrections and the accepted URL difference. All 261 original differences have been manually re-reviewed.
- `msgfmt --check` and `xmllint --noout` pass for the archived PO and TMX.
