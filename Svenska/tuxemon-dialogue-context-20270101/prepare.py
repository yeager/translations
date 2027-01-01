import json,polib
from pathlib import Path
p=Path(__file__).parent
base=p.parent/'tuxemon-dialogue-followup-20270101/delivery/mods/tuxemon/l18n/sv_SE/LC_MESSAGES/base.po'
po=polib.pofile(str(base))
en=polib.pofile(str(p.parent/'tuxemon-sv-current/base.en.po'),check_for_duplicates=False)
sources={e.msgid:e.msgstr for e in reversed(en)}
edits={
'spyder_nimrod_argon1':'Vi utkämpar krig med människor och Tuxemon. Många har dött, ännu fler har skadats.\nAtt använda robotar i stället är den enda moraliskt försvarbara handlingsvägen.',
'eclipse_lionmountain_enforcer4':'Det ser ut som att du klarar det här. Kanske är du den enda som kan göra det.',
}
changes=[];focus=polib.POFile();focus.metadata=po.metadata
for k,v in edits.items():
 e=po.find(k);assert e and e.msgstr!=v and k in sources
 changes.append({'key':k,'source':sources[k],'before':e.msgstr,'after':v})
 e.msgstr=v
 focus.append(polib.POEntry(msgctxt=k,msgid=sources[k],msgstr=v))
po.save(str(p/'delivery/mods/tuxemon/l18n/sv_SE/LC_MESSAGES/base.po'))
focus.save(str(p/'focused.po'))
(p/'changes.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2)+'\n')
(p/'text.txt').write_text('\n'.join(edits.values())+'\n')
