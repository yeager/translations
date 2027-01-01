# Tuxemon Swedish consolidated delivery

The development catalog under delivery contains 5,400 translations.
Reviewed dialogue and terminology changes were merged with conflict checks.
The separate weblate-sv.po follows the 2,052-key Weblate snapshot, with
2,051 translated entries. One source entry has no English text.

The development source contains duplicate keys. In particular,
tm_all_in_description has conflicting All In and Leaf Barrage texts.
The Swedish value follows the All In item slug and its learn_tm effect,
verified against mods/tuxemon/db/item/tm_all_in.yaml at revision
30b0514c9d451343e23980ba5baef4fd4d7545e9. The source collision remains
an upstream issue. The Weblate snapshot has its own source keys.

Tuxemon's locale finder, compiler and translator loaded the full development
catalog. Source-pair checks found no placeholder or trailing-newline
differences. The symbolic-key PO itself has one msgfmt newline error because
the game keys and display texts use different conventions. The source-pair
diagnostic passes msgfmt and l10n-lint with three warnings. The other language
tools and terminology and translation-memory checks were also run.

Weblate still reports the component locked and Swedish unavailable (HTTP 404).
No upload was attempted. Full interactive gameplay was not tested.

Two further dialogue passages clarify fixed damage against Wood types and the description of the Shaft leader. They are recorded in reviewed-dialogue.json. The current Weblate export has migrated symbolic keys to msgctxt, with English display text in msgid. The context-aware Weblate delivery is in tuxemon-weblate-refresh-20270102. The weblate-sv.po here retains the earlier symbolic-key format for reproducibility.

The bestiary review also clarified the extent of Magmaturtle's cooling and how Tux moves stronger prey across ice. These two source texts are empty in the Weblate export, so the changes apply only to the development catalog. The reviewed-bestiary.json overlay is included in the build.
