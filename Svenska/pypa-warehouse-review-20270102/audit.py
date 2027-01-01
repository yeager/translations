from pathlib import Path
import polib,re,json
p=Path(__file__).resolve().parent
po=polib.pofile(str(p/'live.po'))
def targets(e):return list(e.msgstr_plural.values()) if e.msgid_plural else [e.msgstr]
empty=[e.msgid for e in po if not e.obsolete and not all(targets(e))]
plurals=[e for e in po if e.msgid_plural and not e.obsolete]
bad=[e.msgid for e in plurals if set(e.msgstr_plural)!={0,1} or not all(targets(e))]
report={'entries':len(po),'plural_entries':len(plurals),'incomplete_plural_entries':bad,'untranslated':empty,'note':'The remaining untranslated values are technical labels.'}
(p/'audit.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
print(json.dumps(report,ensure_ascii=False))
