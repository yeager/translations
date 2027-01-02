import json,polib,sys
from pathlib import Path
root=Path(__file__).parent
catalog=polib.pofile(sys.argv[1])
for row in json.loads((root/'changes.json').read_text()):
    entry=catalog.find(row['key'])
    assert entry is not None and not entry.msgstr, row['key']
    entry.msgstr=row['swedish']
catalog.save(sys.argv[2])
