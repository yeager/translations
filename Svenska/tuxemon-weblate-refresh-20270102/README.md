# Tuxemon Weblate context migration

The live English export now uses message context for the symbolic game key and msgid for English display text. A context-aware comparison found the same 2,052 keys and English values as the earlier snapshot. An initial comparison by msgid was misleading because multiple keys share the same display text.

build.py converts the previously reviewed Swedish values to the current Weblate format. All 2,038 nonempty English sources have Swedish values. Fourteen source contexts have empty English text and are left empty in the Weblate catalog. Placeholder checks found no differences.

The live component was locked and Swedish statistics returned HTTP 404. No upload was attempted. The separate development catalog remains in tuxemon-consolidated-fidelity-20270102.

Msgfmt passed. L10n-lint reported 0 errors and 20 warnings. Svlang, Hunspell, Swedish FOSS terminology, Swedish TM and Gitleaks ran. Technical names, markup and game dialogue produce many automated findings. These checks do not prove semantic equivalence.

The source-gaps.json report links the 14 empty Weblate source contexts to the development catalog. Thirteen have English and Swedish text there, while omnichannelarrives2 has neither. These are source gaps requiring upstream correction before the corresponding Weblate entries can be translated. The Weblate candidate keeps them empty.
