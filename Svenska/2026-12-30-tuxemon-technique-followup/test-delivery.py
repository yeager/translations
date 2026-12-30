"""Test the locale package with Tuxemon's own locale components."""
import importlib.util
import sys
import tempfile
from pathlib import Path

root = Path(__file__).resolve().parent
source = Path(sys.argv[1]) / "tuxemon" / "locale"

def load(name):
    spec = importlib.util.spec_from_file_location(name, source / (name + ".py"))
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module

finder = load("finder")
compiler = load("compiler")
translator = load("translator")
package = root / "delivery/mods/tuxemon/l18n"
english = source.parent.parent / "mods/tuxemon/l18n"
locales = finder.LocaleFinder([package, english])
infos = list(locales.search_locales())
assert locales.has_locale("sv_SE")
sv = [i for i in infos if i.locale == "sv_SE" and i.domain == "base"]
en = [i for i in infos if i.locale == "en_US" and i.domain == "base"]
assert len(sv) == len(en) == 1
with tempfile.TemporaryDirectory() as tmp:
    c = compiler.GettextCompiler(Path(tmp))
    for info in (sv[0], en[0]):
        c.compile_gettext(info.path, c.get_mo_path(info.locale, info.category, info.domain))
    t = translator.TranslatorPo("sv_SE", "base", Path(tmp) / "l18n")
    assert t.translate("menu_new_game") == "Nytt spel"
    assert t.format("combat_gain_exp", {"name": "Eeve", "xp": 42}) == "Eeve får 42 XP"
    assert t.translate("crystal_town") == "Crystal"
    import polib
    po = polib.pofile(str(sv[0].path))
    for entry in po:
        if entry.msgstr:
            assert t.translate(entry.msgid) == entry.msgstr, entry.msgid
    print(f"Locale discovered, {sum(bool(e.msgstr) for e in po)} translations loaded, fallback and formatting verified")
