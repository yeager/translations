# Swedish Weblate inventory

The live export inventory covered 30,210 entries in 34 accessible non-glossary components across Noark, Hypha, po4a, EasyEffects, PyPA, Peach and F-Droid. Plural targets were checked separately from singular targets.

Warehouse has two empty technical labels. PyPA packaging has 45 empty entries, previously reviewed as literals and names. F-Droid anti-features and categories have 21 empty image filename entries. HTTP errors for unavailable Swedish translations or inaccessible components are recorded in inventory.json.

A separate placeholder comparison covered ten components. Its one finding is the po4a documentation ASCII diagram, where braces enclose human-readable labels. The labels were translated deliberately and are not runtime interpolation. This heuristic does not establish semantic equivalence or cover every formatting syntax.

The NeoIPC app still has two fuzzy report-language messages. Their reviewed corrections are archived in neoipc-report-language-20270102. Weblate previously rejected submission with HTTP 403 pending contributor agreement acceptance.
