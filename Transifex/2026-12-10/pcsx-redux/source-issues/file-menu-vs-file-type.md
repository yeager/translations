## Problem

The same translatable string `File` is used for both menu labels and a file-type label in the ISO browser. For example, `src/gui/widgets/isobrowser.cc` uses it in the file-type column (`File`) and as a menu title (`File`); other menus use the same gettext key.

These need different Swedish translations: a menu is **Arkiv**, while a file type is **Fil**. Transifex exposes one shared string, so translators cannot represent both correctly.

Please add gettext contexts for the menu and file-type uses (for example `C_("File menu", "File")` and `C_("File type", "File")`) or use distinct source strings.
